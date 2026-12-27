# Water-linked mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adjustment for proportion of deaths linked to water quality"
[3] A="Adjustment"
[4] A="Country" | B="Mali" | C="Burkina Faso" | D="Cote d'Ivoire"
[6] A="Percent of total under 5 mortality attributed to enteric infections in 2019 (GBD 2019 estimates)"
    B  =I72/I71   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.09475887585
    C  =I68/I67   <- as written in C6  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.1320133889
    D  =I70/I69   <- as written in D6  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.08219336687
[7] A="Percent of total under 5 mortality attributed to enteric infections in 2022 (GBD 2021 estimates)"
    B  =H60/H59   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.06671600944
    C  =H56/H55   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.1167914347
    D  =H58/H57   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.07429388203
[8] A="Percent of total under 5 mortality attributed to diarrhea in 2021 (IGME estimates)" [note]
    B  =I208   <- as written in B8  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.11448
    C  =I120   <- as written in C8  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.09191
    D  =I164   <- as written in D8  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.09435
[9] A="Percent of total mortality for people of all ages attributed to enteric infections in 2022 (GBD estimates, included for reference)"
    B  =H44/H43   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.06700141946
    C  =H40/H39   <- as written in C9  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.08400826761
    D  =H42/H41   <- as written in D9  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.04599363958
[10] A="Weight assigned to GBD 2019 estimate"
    B:D  entered values: B=0.17, C=0.17, D=0.17  fmt 0%
[11] A="Weight assigned to GBD 2021 estimate"
    B:D  entered values: B=0.33, C=0.33, D=0.33  fmt 0%
[12] A="Weight assigned to IGME estimate"
    B:D  entered values: B=0.5, C=0.5, D=0.5  fmt 0%
[13] A="Overall best estimate of % under 5 mortality attributable to water quality"
    B:D  =SUMPRODUCT(B6:B8, B$10:B$12)   <- as written in B13  fmt 0.00%
        values: B=0.09536529201, C=0.1069384496, D=0.08566485344
[14] A="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs program contexts"
    B:D  =B13/$H$27   <- as written in B14  fmt #,##0.00
        values: B=0.9844949632, C=1.103969408, D=0.8843533633
[18] A="Calculations for adjustment by total deaths attributed to enteric infections"
[19] A="Trial" | B="Location" | C="Year conducted" | D="% all deaths attributed to enteric infections (GBD 2019)" | E="% under 5 deaths attributed to enteric infections (GBD 2019)" | F="% under 5 deaths attributed to enteric infections (GBD 2021)" | G="% under 5 deaths attributed to diarrhea (IGME)" | H="Overall best estimate" | I="Weight in meta-analysis"
[20] A="Reller 2003" | B="Guatemala" | C="2001-2002"
    D  =(SUMIFS(H$212:H$883, B$212:B$883, "Guatemala", G$212:G$883, 2001, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections")+SUMIFS(H$212:H$883, B$212:B$883, "Guatemala", G$212:G$883, 2002, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections"))/2   <- as written in D20  (pattern 1 of 6 in this row)  fmt 0.0%
        values: D=0.0725902165
    E  =(SUMIFS(H$212:H$883, B$212:B$883, "Guatemala", G$212:G$883, 2001, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections")+SUMIFS(H$212:H$883, B$212:B$883, "Guatemala", G$212:G$883, 2002, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections"))/2   <- as written in E20  (pattern 2 of 6 in this row)  fmt 0.0%
        values: E=0.1624941045
    F  =(SUMIFS(I$1066:I$1226, D$1066:D$1226, "Guatemala", H$1066:H$1226, 2001, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "Guatemala", H$1066:H$1226, 2001, A$1066:A$1226, "All causes")+SUMIFS(I$1066:I$1226, D$1066:D$1226, "Guatemala", H$1066:H$1226, 2002, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "Guatemala", H$1066:H$1226, 2002, A$1066:A$1226, "All causes"))/2   <- as written in F20  (pattern 3 of 6 in this row)  fmt 0.0%
        values: F=0.1786845889
    G  =(SUMIFS(I$886:I$1062, A$886:A$1062, "Guatemala", H$886:H$1062, 2001, E$886:E$1062, "Under 5 years")+(SUMIFS(I$886:I$1062, A$886:A$1062, "Guatemala", H$886:H$1062, 2000, E$886:E$1062, "Under 5 years")))/2   <- as written in G20  (pattern 4 of 6 in this row)  fmt 0.0%
        values: G=0.11398
    H  =SUMPRODUCT(E20:G20, E$25:G$25)   <- as written in H20  (pattern 5 of 6 in this row)  fmt 0.0%
        values: H=0.1435799121
    I  ='Mortality effect'!Q5   <- as written in I20  (pattern 6 of 6 in this row)  fmt 0%
        values: I=0.02053813472
[21] A="Boisson 2013" | B="India" | C="2010-2011"
    D  =(SUMIFS(H$212:H$883, B$212:B$883, "India", G$212:G$883, 2010, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections")+SUMIFS(H$212:H$883, B$212:B$883, "India", G$212:G$883, 2011, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections"))/2   <- as written in D21  (pattern 1 of 6 in this row)  fmt 0.0%
        values: D=0.1015191275
    E  =(SUMIFS(H$212:H$883, B$212:B$883, "India", G$212:G$883, 2010, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections")+SUMIFS(H$212:H$883, B$212:B$883, "India", G$212:G$883, 2011, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections"))/2   <- as written in E21  (pattern 2 of 6 in this row)  fmt 0.0%
        values: E=0.1108883375
    F  =(SUMIFS(I$1066:I$1226, D$1066:D$1226, "India", H$1066:H$1226, 2010, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "India", H$1066:H$1226, 2010, A$1066:A$1226, "All causes")+SUMIFS(I$1066:I$1226, D$1066:D$1226, "India", H$1066:H$1226, 2011, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "India", H$1066:H$1226, 2011, A$1066:A$1226, "All causes"))/2   <- as written in F21  (pattern 3 of 6 in this row)  fmt 0.0%
        values: F=0.1286611562
    G  =(SUMIFS(I$886:I$1062, A$886:A$1062, "India", H$886:H$1062, 2010, E$886:E$1062, "Under 5 years")+(SUMIFS(I$886:I$1062, A$886:A$1062, "India", H$886:H$1062, 2011, E$886:E$1062, "Under 5 years")))/2   <- as written in G21  (pattern 4 of 6 in this row)  fmt 0.0%
        values: G=0.084365
    H  =SUMPRODUCT(E21:G21, E$25:G$25)   <- as written in H21  (pattern 5 of 6 in this row)  fmt 0.0%
        values: H=0.1034916989
    I  ='Mortality effect'!Q6   <- as written in I21  (pattern 6 of 6 in this row)  fmt 0%
        values: I=0.0129467747
[22] A="Luby 2018" | B="Bangladesh" | C="2013-2014" [note]
    D  =(SUMIFS(H$212:H$883, B$212:B$883, "Bangladesh", G$212:G$883, 2013, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections")+SUMIFS(H$212:H$883, B$212:B$883, "Bangladesh", G$212:G$883, 2014, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections"))/2   <- as written in D22  (pattern 1 of 6 in this row)  fmt 0.0%
        values: D=0.0550744905
    E  =(SUMIFS(H$212:H$883, B$212:B$883, "Bangladesh", G$212:G$883, 2013, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections")+SUMIFS(H$212:H$883, B$212:B$883, "Bangladesh", G$212:G$883, 2014, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections"))/2   <- as written in E22  (pattern 2 of 6 in this row)  fmt 0.0%
        values: E=0.051885721
    F  =(SUMIFS(I$1066:I$1226, D$1066:D$1226, "Bangladesh", H$1066:H$1226, 2013, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "Bangladesh", H$1066:H$1226, 2013, A$1066:A$1226, "All causes")+SUMIFS(I$1066:I$1226, D$1066:D$1226, "Bangladesh", H$1066:H$1226, 2014, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "Bangladesh", H$1066:H$1226, 2014, A$1066:A$1226, "All causes"))/2   <- as written in F22  (pattern 3 of 6 in this row)  fmt 0.0%
        values: F=0.05901184679
    G  =(SUMIFS(I$886:I$1062, A$886:A$1062, "Bangladesh", H$886:H$1062, 2013, E$886:E$1062, "Under 5 years")+(SUMIFS(I$886:I$1062, A$886:A$1062, "Bangladesh", H$886:H$1062, 2014, E$886:E$1062, "Under 5 years")))/2   <- as written in G22  (pattern 4 of 6 in this row)  fmt 0.0%
        values: G=0.063945
    H  =SUMPRODUCT(E22:G22, E$25:G$25)   <- as written in H22  (pattern 5 of 6 in this row)  fmt 0.0%
        values: H=0.06026698201
    I  ='Mortality effect'!Q7   <- as written in I22  (pattern 6 of 6 in this row)  fmt 0%
        values: I=0.2860315298
[23] A="Null 2018" | B="Kenya" | C="2014-2016" [note]
    D  =SUMIFS(H$212:H$883, B$212:B$883, "Kenya", G$212:G$883, 2015, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections")   <- as written in D23  (pattern 1 of 6 in this row)  fmt 0.0%
        values: D=0.086877618
    E  =SUMIFS(H$212:H$883, B$212:B$883, "Kenya", G$212:G$883, 2015, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections")   <- as written in E23  (pattern 2 of 6 in this row)  fmt 0.0%
        values: E=0.191857031
    F  =(SUMIFS(I$1066:I$1226, D$1066:D$1226, "Kenya", H$1066:H$1226, 2015, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "Kenya", H$1066:H$1226, 2015, A$1066:A$1226, "All causes"))   <- as written in F23  (pattern 3 of 6 in this row)  fmt 0.0%
        values: F=0.1633283994
    G  =(SUMIFS(I$886:I$1062, A$886:A$1062, "Kenya", H$886:H$1062, 2015, E$886:E$1062, "Under 5 years"))   <- as written in G23  (pattern 4 of 6 in this row)  fmt 0.0%
        values: G=0.08147
    H  =SUMPRODUCT(E23:G23, E$25:G$25)   <- as written in H23  (pattern 5 of 6 in this row)  fmt 0.0%
        values: H=0.1272490671
    I  ='Mortality effect'!Q8   <- as written in I23  (pattern 6 of 6 in this row)  fmt 0%
        values: I=0.4275814251
[24] A="Humphrey 2019" | B="Zimbabwe" | C="2013-2016" [note]
    D  =(SUMIFS(H$212:H$883, B$212:B$883, "Zimbabwe", G$212:G$883, 2013, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections")+SUMIFS(H$212:H$883, B$212:B$883, "Zimbabwe", G$212:G$883, 2016, A$212:A$883, "deaths", D$212:D$883, "All Ages", E$212:E$883, "Enteric infections"))/2   <- as written in D24  (pattern 1 of 6 in this row)  fmt 0.0%
        values: D=0.0406988305
    E  =(SUMIFS(H$212:H$883, B$212:B$883, "Zimbabwe", G$212:G$883, 2013, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections")+SUMIFS(H$212:H$883, B$212:B$883, "Zimbabwe", G$212:G$883, 2016, A$212:A$883, "deaths", D$212:D$883, "Under 5", E$212:E$883, "Enteric infections"))/2   <- as written in E24  (pattern 2 of 6 in this row)  fmt 0.0%
        values: E=0.057726903
    F  =(SUMIFS(I$1066:I$1226, D$1066:D$1226, "Zimbabwe", H$1066:H$1226, 2013, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "Zimbabwe", H$1066:H$1226, 2013, A$1066:A$1226, "All causes")+SUMIFS(I$1066:I$1226, D$1066:D$1226, "Zimbabwe", H$1066:H$1226, 2016, A$1066:A$1226, "Enteric infections")/SUMIFS(I$1066:I$1226, D$1066:D$1226, "Zimbabwe", H$1066:H$1226, 2016, A$1066:A$1226, "All causes"))/2   <- as written in F24  (pattern 3 of 6 in this row)  fmt 0.0%
        values: F=0.09577027771
    G  =(SUMIFS(I$886:I$1062, A$886:A$1062, "Zimbabwe", H$886:H$1062, 2013, E$886:E$1062, "Under 5 years")+(SUMIFS(I$886:I$1062, A$886:A$1062, "Zimbabwe", H$886:H$1062, 2016, E$886:E$1062, "Under 5 years")))/2   <- as written in G24  (pattern 4 of 6 in this row)  fmt 0.0%
        values: G=0.08269
    H  =SUMPRODUCT(E24:G24, E$25:G$25)   <- as written in H24  (pattern 5 of 6 in this row)  fmt 0.0%
        values: H=0.08276276516
    I  ='Mortality effect'!Q9   <- as written in I24  (pattern 6 of 6 in this row)  fmt 0%
        values: I=0.2529021356
[25] A="Weight assigned to each source" [note]
    E:G  entered values: E=0.17, F=0.33, G=0.5  fmt 0%
[26] A="Weighted average of all sources (old)"
    D  =SUMPRODUCT(D20:D24,I20:I24)   <- as written in D26  fmt 0.0%
        values: D=0.06599833056
[27] A="Weighted average of all sources (updated)"
    H  =SUMPRODUCT(H20:H24, I20:I24)   <- as written in H27  fmt 0.0%
        values: H=0.09686722185
[29] A="GBD 2021 raw estimates (for Uduma countries of operation)" [note]
[30] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[31] A="Deaths" | B="Burkina Faso" | C="Both" | D="All Ages" | E="All causes" | F="Number"
    G:J  entered values: G=2021, H=218412.0892, I=191972.7123, J=249301.4467
[32] A="Deaths" | B="Burkina Faso" | C="Both" | D="All Ages" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2021, H=16415.24015, I=11870.88289, J=21410.31681
[33] A="Deaths" | B="Cote d'Ivoire" | C="Both" | D="All Ages" | E="All causes" | F="Number"
    G:J  entered values: G=2021, H=208534.6406, I=180648.2977, J=243892.8071
[34] A="Deaths" | B="Cote d'Ivoire" | C="Both" | D="All Ages" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2021, H=8690.681636, I=5626.93956, J=12225.58256
[35] A="Deaths" | B="Mali" | C="Both" | D="All Ages" | E="All causes" | F="Number"
    G:J  entered values: G=2021, H=233833.246, I=208165.1058, J=265176.323
[36] A="Deaths" | B="Mali" | C="Both" | D="All Ages" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2021, H=13103.28443, I=8843.525228, J=18415.24636
[37] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="All causes" | F="Number"
    G:J  entered values: G=2021, H=8972273.752, I=8248863.968, J=9889161.256
[38] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2021, H=547555.0464, I=411694.1843, J=706298.0331
[39] A="Deaths" | B="Burkina Faso" | C="Both" | D="All Ages" | E="All causes" | F="Number"
    G:J  entered values: G=2022, H=191903.9923, I=167137.3856, J=222837.7354
[40] A="Deaths" | B="Burkina Faso" | C="Both" | D="All Ages" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2022, H=16121.52194, I=11652.51119, J=21143.01287
[41] A="Deaths" | B="Cote d'Ivoire" | C="Both" | D="All Ages" | E="All causes" | F="Number"
    G:J  entered values: G=2022, H=181674.2515, I=154251.8872, J=217129.7896
[42] A="Deaths" | B="Cote d'Ivoire" | C="Both" | D="All Ages" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2022, H=8355.860044, I=5418.09451, J=11667.2507
[43] A="Deaths" | B="Mali" | C="Both" | D="All Ages" | E="All causes" | F="Number"
    G:J  entered values: G=2022, H=196147.5007, I=171552.0375, J=228257.2248
[44] A="Deaths" | B="Mali" | C="Both" | D="All Ages" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2022, H=13142.16097, I=8769.102905, J=18749.23507
[45] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="All causes" | F="Number"
    G:J  entered values: G=2022, H=7360752.553, I=6647690.883, J=8323807.054
[46] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2022, H=533511.0669, I=397700.7312, J=685168.8071
[47] A="Deaths" | B="Burkina Faso" | C="Both" | D="Under 5" | E="All causes" | F="Number"
    G:J  entered values: G=2021, H=87795.18295, I=71094.39559, J=108797.9643
[48] A="Deaths" | B="Burkina Faso" | C="Both" | D="Under 5" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2021, H=10464.57106, I=7078.13017, J=14779.89307
[49] A="Deaths" | B="Cote d'Ivoire" | C="Both" | D="Under 5" | E="All causes" | F="Number"
    G:J  entered values: G=2021, H=64360.88145, I=54232.13582, J=76089.37335
[50] A="Deaths" | B="Cote d'Ivoire" | C="Both" | D="Under 5" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2021, H=4924.248268, I=3010.299047, J=7768.007315
[51] A="Deaths" | B="Mali" | C="Both" | D="Under 5" | E="All causes" | F="Number"
    G:J  entered values: G=2021, H=101133.3165, I=83780.89004, J=123454.9498
[52] A="Deaths" | B="Mali" | C="Both" | D="Under 5" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2021, H=6716.162412, I=4346.417163, J=9690.411086
[53] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="All causes" | F="Number"
    G:J  entered values: G=2021, H=2437813.006, I=2043660.076, J=2925124.735
[54] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2021, H=266811.8655, I=186234.9029, J=365530.9759
[55] A="Deaths" | B="Burkina Faso" | C="Both" | D="Under 5" | E="All causes" | F="Number"
    G:J  entered values: G=2022, H=87041.4515, I=69911.5109, J=109160.9311
[56] A="Deaths" | B="Burkina Faso" | C="Both" | D="Under 5" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2022, H=10165.696, I=6772.015029, J=14479.69293
[57] A="Deaths" | B="Cote d'Ivoire" | C="Both" | D="Under 5" | E="All causes" | F="Number"
    G:J  entered values: G=2022, H=61903.73156, I=52165.40891, J=73287.32732
[58] A="Deaths" | B="Cote d'Ivoire" | C="Both" | D="Under 5" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2022, H=4599.06853, I=2805.850453, J=7234.303843
[59] A="Deaths" | B="Mali" | C="Both" | D="Under 5" | E="All causes" | F="Number"
    G:J  entered values: G=2022, H=100525.4418, I=81913.23671, J=124273.0798
[60] A="Deaths" | B="Mali" | C="Both" | D="Under 5" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2022, H=6706.656324, I=4256.952894, J=9957.117642
[61] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="All causes" | F="Number"
    G:J  entered values: G=2022, H=2363137.462, I=1967503.673, J=2856162.32
[62] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Number"
    G:J  entered values: G=2022, H=252315.6149, I=175179.7793, J=342966.7149
[64] A="GBD 2019 raw estimates (for Uduma countries of operation)" [note]
[66] A="Condition" | B="Sex" | C="Age" | D="Location" | E="Measure" | F="Unit" | G="Forecast Scenario" | H="Year" | I="Value" | J="Lower" | K="Upper" | L="Data Suite"
[67] A="All causes" | B="Both" | C="Under 5" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD 2019"
    H:K  entered values: H=2019, I=98779.14033, J=78328.17393, K=124689.1181
[68] A="Enteric infections" | B="Both" | C="Under 5" | D="Burkina Faso" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD 2019"
    H:K  entered values: H=2019, I=13040.16907, J=7958.852264, K=19814.25636
    M  =I68/I67   <- as written in M68  fmt 0.0%
        values: M=0.1320133889
[69] A="All causes" | B="Both" | C="Under 5" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD 2019"
    H:K  entered values: H=2019, I=64816.60409, J=54290.73842, K=77050.05129
[70] A="Enteric infections" | B="Both" | C="Under 5" | D="Cote d'Ivoire" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD 2019"
    H:K  entered values: H=2019, I=5327.494919, J=2425.335272, K=10486.67826
[71] A="All causes" | B="Both" | C="Under 5" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD 2019"
    H:K  entered values: H=2019, I=109642.6225, J=89492.16314, K=135257.4143
[72] A="Enteric infections" | B="Both" | C="Under 5" | D="Mali" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD 2019"
    H:K  entered values: H=2019, I=10389.61166, J=6782.903587, K=15224.07262
[74] A="UN IGME raw data (for Uduma countries of operation)" [note]
[76] A="Geographic area" | B="Indicator" | C="Cause of death" | D="Sex" | E="Age group" | F="SERIES_NAME" | G="Unit of measure" | H="TIME_PERIOD" | I="OBS_VALUE" | J="LOWER_BOUND" | K="UPPER_BOUND"
[77] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2000, I=6545.931851, J=5670, K=7470
[78] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2001, I=6073.38212, J=5270, K=7020
[79] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2002, I=6268.453303, J=5440, K=7220
[80] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2003, I=6601.049802, J=5780, K=7600
[81] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2004, I=7481.640476, J=6550, K=8540
[82] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2005, I=7914.745882, J=6960, K=9070
[83] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2006, I=8285.14323, J=7270, K=9410
[84] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2007, I=7586.724241, J=6630, K=8620
[85] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2008, I=6404.270705, J=5490, K=7350
[86] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2009, I=5874.760082, J=4950, K=6850
[87] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2010, I=5532.940774, J=4690, K=6570
[88] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2011, I=5671.576262, J=4780, K=6660
[89] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2012, I=5622.132003, J=4650, K=6700
[90] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2013, I=6534.493931, J=5250, K=7990
[91] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2014, I=6803.543453, J=5350, K=8600
[92] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2015, I=7551.161236, J=5840, K=9850
[93] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2016, I=7871.423952, J=5880, K=10500
[94] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2017, I=7607.621928, J=5480, K=10500
[95] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2018, I=7113.48681, J=4900, K=10200
[96] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2019, I=6755.925506, J=4550, K=10000
[97] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2020, I=6254.30197, J=4090, K=9740
[98] A="Burkina Faso" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2021, I=5845.368059, J=3660, K=9430
[99] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2000
    I:K  entered values: I=0.07076, J=0.06129, K=0.08075  fmt 0.0%
[100] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2001
    I:K  entered values: I=0.06628, J=0.05751, K=0.07661  fmt 0.0%
[101] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2002
    I:K  entered values: I=0.06924, J=0.06009, K=0.07976  fmt 0.0%
[102] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2003
    I:K  entered values: I=0.07262, J=0.06359, K=0.08361  fmt 0.0%
[103] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2004
    I:K  entered values: I=0.08447, J=0.07395, K=0.09641  fmt 0.0%
[104] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2005
    I:K  entered values: I=0.09038, J=0.07947, K=0.10357  fmt 0.0%
[105] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2006
    I:K  entered values: I=0.09543, J=0.08374, K=0.10838  fmt 0.0%
[106] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2007
    I:K  entered values: I=0.08878, J=0.07758, K=0.10087  fmt 0.0%
[107] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2008
    I:K  entered values: I=0.07649, J=0.06557, K=0.08778  fmt 0.0%
[108] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2009
    I:K  entered values: I=0.07063, J=0.05952, K=0.08236  fmt 0.0%
[109] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2010
    I:K  entered values: I=0.06801, J=0.05764, K=0.08075  fmt 0.0%
[110] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2011
    I:K  entered values: I=0.07123, J=0.06003, K=0.08364  fmt 0.0%
[111] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2012
    I:K  entered values: I=0.0701, J=0.05798, K=0.08354  fmt 0.0%
[112] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2013
    I:K  entered values: I=0.08486, J=0.06818, K=0.10376  fmt 0.0%
[113] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2014
    I:K  entered values: I=0.09024, J=0.07096, K=0.11407  fmt 0.0%
[114] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2015
    I:K  entered values: I=0.10201, J=0.0789, K=0.13307  fmt 0.0%
[115] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2016
    I:K  entered values: I=0.10911, J=0.08151, K=0.14555  fmt 0.0%
[116] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2017
    I:K  entered values: I=0.1083, J=0.07801, K=0.14948  fmt 0.0%
[117] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2018
    I:K  entered values: I=0.1031, J=0.07102, K=0.14784  fmt 0.0%
[118] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2019
    I:K  entered values: I=0.10162, J=0.06844, K=0.15042  fmt 0.0%
[119] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2020
    I:K  entered values: I=0.09624, J=0.06294, K=0.14988  fmt 0.0%
[120] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2021
    I:K  entered values: I=0.09191, J=0.05755, K=0.14827  fmt 0.0%
[121] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2000, I=8847.803774, J=7700, K=10200
[122] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2001, I=8229.144629, J=7160, K=9620
[123] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2002, I=7664.940308, J=6550, K=8840
[124] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2003, I=6891.366327, J=5890, K=7960
[125] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2004, I=5898.478986, J=4990, K=6860
[126] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2005, I=6574.944233, J=5590, K=7590
[127] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2006, I=6614.752026, J=5660, K=7680
[128] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2007, I=6739.66444, J=5710, K=7880
[129] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2008, I=5434.014502, J=4570, K=6420
[130] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2009, I=5374.143144, J=4460, K=6380
[131] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2010, I=5233.91206, J=4340, K=6260
[132] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2011, I=6503.586943, J=5430, K=7720
[133] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2012, I=7939.544791, J=6640, K=9330
[134] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2013, I=8687.89899, J=7230, K=10300
[135] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2014, I=9636.054972, J=7950, K=11700
[136] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2015, I=10016.88816, J=8150, K=12300
[137] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2016, I=9368.462128, J=7470, K=11700
[138] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2017, I=8536.290757, J=6700, K=10900
[139] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2018, I=7596.436995, J=5810, K=9830
[140] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2019, I=6960.85133, J=5170, K=9200
[141] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2020, I=6716.945348, J=4780, K=9170
[142] A="Côte d'Ivoire" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2021, I=6421.176553, J=4360, K=9130
[143] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2000
    I:K  entered values: I=0.08473, J=0.07374, K=0.09768  fmt 0.0%
[144] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2001
    I:K  entered values: I=0.07869, J=0.06846, K=0.09198  fmt 0.0%
[145] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2002
    I:K  entered values: I=0.07373, J=0.063, K=0.08503  fmt 0.0%
[146] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2003
    I:K  entered values: I=0.06734, J=0.05755, K=0.07778  fmt 0.0%
[147] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2004
    I:K  entered values: I=0.0589, J=0.04983, K=0.0685  fmt 0.0%
[148] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2005
    I:K  entered values: I=0.06776, J=0.05761, K=0.07822  fmt 0.0%
[149] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2006
    I:K  entered values: I=0.06959, J=0.05955, K=0.0808  fmt 0.0%
[150] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2007
    I:K  entered values: I=0.07266, J=0.06156, K=0.08495  fmt 0.0%
[151] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2008
    I:K  entered values: I=0.06019, J=0.05062, K=0.07111  fmt 0.0%
[152] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2009
    I:K  entered values: I=0.0613, J=0.05087, K=0.07277  fmt 0.0%
[153] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2010
    I:K  entered values: I=0.06111, J=0.05068, K=0.0731  fmt 0.0%
[154] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2011
    I:K  entered values: I=0.0776, J=0.06479, K=0.09211  fmt 0.0%
[155] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2012
    I:K  entered values: I=0.09684, J=0.08099, K=0.1138  fmt 0.0%
[156] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2013
    I:K  entered values: I=0.10896, J=0.09068, K=0.12918  fmt 0.0%
[157] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2014
    I:K  entered values: I=0.12445, J=0.10267, K=0.1511  fmt 0.0%
[158] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2015
    I:K  entered values: I=0.13229, J=0.10764, K=0.16245  fmt 0.0%
[159] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2016
    I:K  entered values: I=0.1253, J=0.09991, K=0.15648  fmt 0.0%
[160] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2017
    I:K  entered values: I=0.11537, J=0.09055, K=0.14732  fmt 0.0%
[161] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2018
    I:K  entered values: I=0.10483, J=0.08018, K=0.13565  fmt 0.0%
[162] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2019
    I:K  entered values: I=0.09878, J=0.07337, K=0.13056  fmt 0.0%
[163] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2020
    I:K  entered values: I=0.09694, J=0.06899, K=0.13235  fmt 0.0%
[164] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2021
    I:K  entered values: I=0.09435, J=0.06406, K=0.13415  fmt 0.0%
[165] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2000, I=14567.17129, J=13300, K=16200
[166] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2001, I=14215.45011, J=13000, K=15800
[167] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2002, I=14340.89986, J=13100, K=15900
[168] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2003, I=12962.25999, J=11800, K=14400
[169] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2004, I=12522.22055, J=11400, K=14000
[170] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2005, I=11750.2944, J=10600, K=13100
[171] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2006, I=11892.24967, J=10800, K=13200
[172] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2007, I=13214.41515, J=11900, K=14700
[173] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2008, I=12325.55338, J=11100, K=13600
[174] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2009, I=12951.26714, J=11700, K=14500
[175] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2010, I=12286.15585, J=11000, K=13700
[176] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2011, I=12250.24002, J=10800, K=13800
[177] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2012, I=10722.78802, J=9420, K=12100
[178] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2013, I=10416.47435, J=9040, K=11700
[179] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2014, I=10159.16624, J=8740, K=11600
[180] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2015, I=11141.0503, J=9510, K=12900
[181] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2016, I=11035.02392, J=9250, K=12800
[182] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2017, I=11221.38197, J=9310, K=13100
[183] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2018, I=11070.56479, J=9000, K=13100
[184] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2019, I=10853.27517, J=8700, K=13300
[185] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2020, I=10444.21474, J=8010, K=13200
[186] A="Mali" | B="Deaths" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="Number of deaths"
    H:K  entered values: H=2021, I=9790.32272, J=7230, K=12800
[187] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2000
    I:K  entered values: I=0.15343, J=0.14008, K=0.17063  fmt 0.0%
[188] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2001
    I:K  entered values: I=0.1536, J=0.14047, K=0.17072  fmt 0.0%
[189] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2002
    I:K  entered values: I=0.15481, J=0.14141, K=0.17164  fmt 0.0%
[190] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2003
    I:K  entered values: I=0.13935, J=0.12685, K=0.1548  fmt 0.0%
[191] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2004
    I:K  entered values: I=0.1349, J=0.12281, K=0.15082  fmt 0.0%
[192] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2005
    I:K  entered values: I=0.12624, J=0.11388, K=0.14074  fmt 0.0%
[193] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2006
    I:K  entered values: I=0.12764, J=0.11592, K=0.14168  fmt 0.0%
[194] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2007
    I:K  entered values: I=0.14247, J=0.1283, K=0.15848  fmt 0.0%
[195] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2008
    I:K  entered values: I=0.13313, J=0.11989, K=0.14689  fmt 0.0%
[196] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2009
    I:K  entered values: I=0.14015, J=0.12661, K=0.15691  fmt 0.0%
[197] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2010
    I:K  entered values: I=0.13304, J=0.11912, K=0.14835  fmt 0.0%
[198] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2011
    I:K  entered values: I=0.13352, J=0.11771, K=0.15041  fmt 0.0%
[199] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2012
    I:K  entered values: I=0.11692, J=0.10271, K=0.13194  fmt 0.0%
[200] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2013
    I:K  entered values: I=0.11449, J=0.09936, K=0.1286  fmt 0.0%
[201] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2014
    I:K  entered values: I=0.11251, J=0.09679, K=0.12846  fmt 0.0%
[202] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2015
    I:K  entered values: I=0.12463, J=0.10639, K=0.14431  fmt 0.0%
[203] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2016
    I:K  entered values: I=0.12428, J=0.10417, K=0.14415  fmt 0.0%
[204] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2017
    I:K  entered values: I=0.12736, J=0.10567, K=0.14869  fmt 0.0%
[205] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2018
    I:K  entered values: I=0.12543, J=0.10197, K=0.14843  fmt 0.0%
[206] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2019
    I:K  entered values: I=0.12514, J=0.10031, K=0.15335  fmt 0.0%
[207] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2020
    I:K  entered values: I=0.12154, J=0.09322, K=0.15361  fmt 0.0%
[208] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H  entered values: H=2021
    I:K  entered values: I=0.11448, J=0.08454, K=0.14967  fmt 0.0%
[210] A="GBD 2019 raw data (for Kremer et al.)" [note]
[211] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[212] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.117682713, I=0.147003699, J=0.091416931
[213] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.100542195, I=0.129911741, J=0.079671727
[214] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.051674175, I=0.064419699, J=0.040822959
[215] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.025549862, I=0.029879862, J=0.02191678
[216] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.07500268, I=0.097205767, J=0.05585102
[217] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076758024, I=0.109200061, J=0.055682902
[218] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.045754979, I=0.057299903, J=0.035957652
[219] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.022919418, I=0.026770631, J=0.019646147
[220] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.070690611, I=0.093364733, J=0.052438801
[221] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.073205154, I=0.106518671, J=0.05220167
[222] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.045588094, I=0.056800655, J=0.035418004
[223] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.02272029, I=0.026614434, J=0.01940964
[224] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.067076695, I=0.088878788, J=0.049017598
[225] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.069259949, I=0.102963981, J=0.048113478
[226] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.045622313, I=0.056683642, J=0.035508953
[227] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.022528682, I=0.02647552, J=0.019168795
[228] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.061926008, I=0.083294832, J=0.044594366
[229] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.064598788, I=0.099906873, J=0.043323604
[230] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.045350255, I=0.056749033, J=0.035159765
[231] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.022114105, I=0.025950961, J=0.018872214
[232] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.055891986, I=0.077335201, J=0.039472778
[233] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.055508861, I=0.093692981, J=0.034457699
[234] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.041391216, I=0.052069608, J=0.032378082
[235] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.021013545, I=0.024498751, J=0.017869854
[236] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.054686595, I=0.076418873, J=0.037684767
[237] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.055555533, I=0.095062332, J=0.034355178
[238] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.039931369, I=0.050294395, J=0.031376451
[239] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02072949, I=0.024280545, J=0.017667987
[240] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.051993409, I=0.072743441, J=0.034820343
[241] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.055689477, I=0.098790715, J=0.033645932
[242] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.036397409, I=0.045360441, J=0.028453656
[243] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020094511, I=0.023456928, J=0.017155981
[244] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.051778033, I=0.072663424, J=0.033880862
[245] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.054459504, I=0.098707149, J=0.032506629
[246] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.035068721, I=0.043742368, J=0.027446655
[247] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019854928, I=0.022996715, J=0.01686033
[248] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.055101699, I=0.07727607, J=0.035745794
[249] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.054629788, I=0.100512532, J=0.032296391
[250] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.034554717, I=0.043498706, J=0.026857217
[251] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.019704898, I=0.023032166, J=0.016794114
[252] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.053628109, I=0.075383911, J=0.035098147
[253] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.054070939, I=0.100770258, J=0.031280112
[254] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.035762075, I=0.044697368, J=0.02787242
[255] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.01995611, I=0.023254972, J=0.017043282
[256] A="Deaths" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.052212647, I=0.075795113, J=0.033331869
[257] A="Deaths" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.048876008, I=0.096562704, J=0.026642871
[258] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.043804082, I=0.056728013, J=0.032280259
[259] A="YLDs (Years Lived with Disability)" | B="Bangladesh" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020518637, I=0.024005607, J=0.017531193
[260] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.182504045, I=0.201262698, J=0.163492607
[261] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.096265637, I=0.103665428, J=0.089011577
[262] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.121018418, I=0.143137005, J=0.098830805
[263] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.034842165, I=0.039632463, J=0.030389339
[264] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.163644248, I=0.18459277, J=0.14268145
[265] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.07398536, I=0.080422237, J=0.067837346
[266] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.115286985, I=0.138569738, J=0.093397817
[267] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.029920331, I=0.034150593, J=0.026046501
[268] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.161343961, I=0.181379838, J=0.14153758
[269] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.071195073, I=0.077481135, J=0.065350571
[270] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.114489213, I=0.137255115, J=0.092912572
[271] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.028978363, I=0.033116878, J=0.0252009
[272] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.160052204, I=0.179567658, J=0.140214477
[273] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.06789773, I=0.074053727, J=0.062229924
[274] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.113793634, I=0.137326797, J=0.091527396
[275] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.028025837, I=0.032066657, J=0.02433301
[276] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.156288903, I=0.174968299, J=0.137077367
[277] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.059166998, I=0.064346974, J=0.054336235
[278] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.112952968, I=0.139146995, J=0.089732244
[279] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.026257979, I=0.030199076, J=0.02275931
[280] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.139107481, I=0.156766545, J=0.122088687
[281] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.044755814, I=0.049550628, J=0.040769615
[282] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.113047212, I=0.140124691, J=0.090027104
[283] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.022598781, I=0.025885511, J=0.019559852
[284] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.13455217, I=0.151308539, J=0.119159504
[285] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.042555862, I=0.047251923, J=0.03879345
[286] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.111222094, I=0.135675077, J=0.088403301
[287] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02182783, I=0.024934387, J=0.018933071
[288] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.12592931, I=0.141947096, J=0.111228874
[289] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.038370034, I=0.042315924, J=0.034883407
[290] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.103802409, I=0.127567575, J=0.081619396
[291] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020111985, I=0.02294601, J=0.017310599
[292] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.124465004, I=0.141327394, J=0.10837554
[293] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.037009416, I=0.040705928, J=0.033721181
[294] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.099555801, I=0.123142603, J=0.07704086
[295] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019256562, I=0.022041774, J=0.016618465
[296] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.121247725, I=0.137934001, J=0.105619857
[297] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.035419269, I=0.039442775, J=0.032225979
[298] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.096234784, I=0.120479936, J=0.073807316
[299] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.018454378, I=0.021215166, J=0.015886859
[300] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.119633632, I=0.137432532, J=0.102862062
[301] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.034535494, I=0.038366631, J=0.031322825
[302] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.093765271, I=0.116498801, J=0.073466487
[303] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.017530814, I=0.020075238, J=0.015125982
[304] A="Deaths" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.110346134, I=0.133551744, J=0.091411077
[305] A="Deaths" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.03104269, I=0.03431454, J=0.028129454
[306] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.091934991, I=0.116780355, J=0.069889209
[307] A="YLDs (Years Lived with Disability)" | B="Guatemala" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.016582947, I=0.019271417, J=0.014282738
[308] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.139588793, I=0.168272556, J=0.112220266
[309] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.135671093, I=0.179502932, J=0.099788584
[310] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.034721126, I=0.043053417, J=0.027785461
[311] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.025576731, I=0.029557152, J=0.022181372
[312] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.131821204, I=0.154151687, J=0.111264589
[313] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.123545961, I=0.168161356, J=0.09116009
[314] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.037436785, I=0.046120015, J=0.030056935
[315] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.025655736, I=0.029641508, J=0.022231144
[316] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.129518015, I=0.150525753, J=0.109104891
[317] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.120676279, I=0.164603138, J=0.089513773
[318] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.039571207, I=0.048558009, J=0.031780137
[319] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.024783045, I=0.02864293, J=0.021495352
[320] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.127427977, I=0.14805564, J=0.108783222
[321] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.118845606, I=0.163405521, J=0.088081087
[322] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.042011036, I=0.051603828, J=0.033534589
[323] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.023673604, I=0.027335091, J=0.020516049
[324] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.124025244, I=0.143634271, J=0.104707053
[325] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.114182163, I=0.156996931, J=0.083450903
[326] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.045097898, I=0.055550029, J=0.035925536
[327] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.021475075, I=0.024883964, J=0.018591477
[328] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.113058168, I=0.131255416, J=0.094505365
[329] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.102226966, I=0.145921897, J=0.072145324
[330] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.039028625, I=0.048002623, J=0.031105782
[331] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.016465293, I=0.019014859, J=0.014228924
[332] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.108718507, I=0.124591868, J=0.091235562
[333] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.100811289, I=0.145742078, J=0.07023715
[334] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.037373532, I=0.045881587, J=0.029504461
[335] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.01645222, I=0.018936404, J=0.014200444
[336] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.098920468, I=0.115202281, J=0.081968715
[337] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.091616659, I=0.137606819, J=0.062409516
[338] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.033172621, I=0.041389581, J=0.025907874
[339] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.017092598, I=0.019663147, J=0.014821581
[340] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.091675183, I=0.10886018, J=0.074347823
[341] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.087064205, I=0.133551949, J=0.057836145
[342] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.031282658, I=0.039490082, J=0.024215793
[343] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.017453579, I=0.020022464, J=0.015128854
[344] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.083576077, I=0.102950144, J=0.067740129
[345] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.08372176, I=0.130485633, J=0.053596572
[346] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.029910835, I=0.03799562, J=0.023012564
[347] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.01762819, I=0.020275144, J=0.015252292
[348] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.080501084, I=0.098978967, J=0.065191239
[349] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.080953013, I=0.126547595, J=0.051152088
[350] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.028925129, I=0.037151245, J=0.022122386
[351] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.017625521, I=0.020241468, J=0.015221005
[352] A="Deaths" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.076486187, I=0.092748802, J=0.062021941
[353] A="Deaths" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.07472277, I=0.120476949, J=0.046605372
[354] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.02801721, I=0.036408515, J=0.021081799
[355] A="YLDs (Years Lived with Disability)" | B="India" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.017499559, I=0.020146983, J=0.015206833
[356] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.195761336, I=0.258989494, J=0.125072261
[357] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.105306439, I=0.140895274, J=0.071787443
[358] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.077567066, I=0.094879524, J=0.063033948
[359] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.022523422, I=0.025725227, J=0.019714208
[360] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.182127961, I=0.240535612, J=0.110608565
[361] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.08553852, I=0.114804063, J=0.058492439
[362] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.075124539, I=0.091091528, J=0.060713474
[363] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.021438461, I=0.024395682, J=0.018728954
[364] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.176980522, I=0.231101021, J=0.107335838
[365] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.082432729, I=0.110277554, J=0.057250169
[366] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07539232, I=0.091516472, J=0.060829372
[367] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.021372521, I=0.024384698, J=0.018656748
[368] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.18962318, I=0.24510268, J=0.120023205
[369] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.084797675, I=0.111927844, J=0.06019395
[370] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.075802484, I=0.091979566, J=0.061445237
[371] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.02132152, I=0.024289109, J=0.018648058
[372] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.199671933, I=0.247460794, J=0.131963072
[373] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.087297703, I=0.112254294, J=0.06355375
[374] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076592381, I=0.093133233, J=0.062002835
[375] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.021221868, I=0.024204684, J=0.018555597
[376] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.229025456, I=0.274055411, J=0.161701035
[377] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.098579106, I=0.126584101, J=0.073972989
[378] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.077808754, I=0.095431977, J=0.062728432
[379] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.01985131, I=0.022853526, J=0.017311145
[380] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.232006164, I=0.275851323, J=0.166431986
[381] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.099612237, I=0.128497922, J=0.076069075
[382] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.077749361, I=0.095566546, J=0.062408352
[383] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.019816713, I=0.022809012, J=0.017320663
[384] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.216179656, I=0.25951749, J=0.15547449
[385] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.094258402, I=0.122114602, J=0.071719563
[386] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.07692722, I=0.095732789, J=0.061270243
[387] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.019740421, I=0.022743783, J=0.017214195
[388] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.203790082, I=0.244619767, J=0.146173746
[389] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.090284349, I=0.118099253, J=0.068439553
[390] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.076672128, I=0.095465837, J=0.060801224
[391] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.019729512, I=0.022768812, J=0.017189863
[392] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.191857031, I=0.232722851, J=0.137677336
[393] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.086877618, I=0.115384839, J=0.065564857
[394] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.07669649, I=0.09604857, J=0.060391484
[395] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.019763055, I=0.022810444, J=0.017211612
[396] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.179252917, I=0.218947654, J=0.124971633
[397] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.083442819, I=0.111598473, J=0.062607551
[398] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.076746871, I=0.097469623, J=0.06064273
[399] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.019901702, I=0.023002088, J=0.017328122
[400] A="Deaths" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.1734761, I=0.215723008, J=0.119613401
[401] A="Deaths" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.076547203, I=0.104580723, J=0.056694169
[402] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.077351308, I=0.098343831, J=0.060979035
[403] A="YLDs (Years Lived with Disability)" | B="Kenya" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020504013, I=0.0238379, J=0.017826096
[404] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=1996, H=0.898714703, I=0.938449528, J=0.862466366
[405] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=1996, H=0.690132449, I=0.715357863, J=0.662173871
[406] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=1996, H=0.18305575, I=0.218801626, J=0.153719231
[407] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=1996, H=0.165366566, I=0.185362692, J=0.146276909
[408] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.168718264, I=0.204115186, J=0.133109426
[409] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.137329019, I=0.173163444, J=0.104583245
[410] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2001, H=0.174769132, I=0.20598401, J=0.148957791
[411] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2001, H=0.155642938, I=0.172605071, J=0.139154112
[412] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.164776967, I=0.198957966, J=0.128655392
[413] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.128478628, I=0.159735361, J=0.099752665
[414] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2001, H=0.899369047, I=0.936326619, J=0.863262543
[415] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2001, H=0.678178648, I=0.702568705, J=0.652196074
[416] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2002, H=0.896905126, I=0.933931897, J=0.86094345
[417] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2002, H=0.671283575, I=0.695654244, J=0.644870368
[418] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2002, H=0.173023496, I=0.2023879, J=0.147765979
[419] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2002, H=0.153214862, I=0.169024852, J=0.137452753
[420] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.163579047, I=0.196841451, J=0.129057556
[421] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.125850238, I=0.154862159, J=0.099420156
[422] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2003, H=0.894767839, I=0.931788809, J=0.859132114
[423] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2003, H=0.665659062, I=0.688861771, J=0.640252517
[424] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2003, H=0.171330601, I=0.200369282, J=0.147139197
[425] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2003, H=0.151308862, I=0.16602293, J=0.135979056
[426] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.161396134, I=0.193360323, J=0.126858268
[427] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.123419942, I=0.152360288, J=0.099146412
[428] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2005, H=0.889489622, I=0.926938918, J=0.855410073
[429] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2005, H=0.652587052, I=0.675073225, J=0.629548068
[430] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2005, H=0.168422415, I=0.195287742, J=0.146023113
[431] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2005, H=0.147928231, I=0.161249789, J=0.134431263
[432] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.160469517, I=0.190123699, J=0.128405606
[433] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.120568841, I=0.147601486, J=0.098529644
[434] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2010, H=0.872829312, I=0.907390809, J=0.838029453
[435] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2010, H=0.593463707, I=0.616992294, J=0.569435212
[436] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2011, H=0.877360472, I=0.911287895, J=0.842739003
[437] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2011, H=0.601106632, I=0.625568639, J=0.576343657
[438] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2010, H=0.159822607, I=0.181143143, J=0.139107431
[439] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2010, H=0.137347481, I=0.148176691, J=0.125895318
[440] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.155692849, I=0.179678239, J=0.128835677
[441] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.11270262, I=0.137047107, J=0.094365034
[442] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2011, H=0.158408385, I=0.179812999, J=0.137689929
[443] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2011, H=0.138993609, I=0.149961199, J=0.127440236
[444] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.154458071, I=0.177755583, J=0.127378716
[445] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.114055879, I=0.138877, J=0.094708496
[446] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2013, H=0.869808103, I=0.903388156, J=0.834409363
[447] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2013, H=0.576385641, I=0.602708652, J=0.54982048
[448] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2013, H=0.15985884, I=0.180470199, J=0.139546689
[449] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2013, H=0.138951153, I=0.149567975, J=0.127758105
[450] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.149011278, I=0.171728403, J=0.123233925
[451] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.108958361, I=0.135232231, J=0.089547449
[452] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2014, H=0.160914065, I=0.180639376, J=0.140132769
[453] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2014, H=0.138904274, I=0.149275676, J=0.127303008
[454] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.147458222, I=0.170440782, J=0.122695604
[455] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.106964653, I=0.132414643, J=0.087397708
[456] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2014, H=0.866398703, I=0.900636844, J=0.831370377
[457] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2014, H=0.566096826, I=0.592828978, J=0.540861636
[458] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2015, H=0.861491841, I=0.895863892, J=0.826468957
[459] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2015, H=0.552593868, I=0.579616457, J=0.52582506
[460] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2015, H=0.161119486, I=0.180945848, J=0.139379104
[461] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2015, H=0.138021127, I=0.148740624, J=0.126563053
[462] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.146158644, I=0.169905473, J=0.120878062
[463] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.105424615, I=0.131194606, J=0.085555442
[464] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2016, H=0.160417657, I=0.179446116, J=0.139272977
[465] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2016, H=0.136824538, I=0.147244898, J=0.126107799
[466] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.148505783, I=0.1728938, J=0.122758038
[467] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.105452903, I=0.131258485, J=0.085266384
[468] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2016, H=0.859692376, I=0.893607043, J=0.823626486
[469] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2016, H=0.541739864, I=0.569504059, J=0.514328822
[470] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2019, H=0.853725601, I=0.885248485, J=0.820614665
[471] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2019, H=0.507600424, I=0.539801921, J=0.476672386
[472] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2019, H=0.152427905, I=0.169448273, J=0.132541094
[473] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2019, H=0.130200132, I=0.139961579, J=0.120038913
[474] A="Deaths" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.144913409, I=0.170758007, J=0.11805844
[475] A="Deaths" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.099554197, I=0.125351025, J=0.078955164
[476] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=1996, H=0.687996149, I=0.708116883, J=0.667840097
[477] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=1996, H=0.330424119, I=0.358072709, J=0.303117921
[478] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=1996, H=0.044396591, I=0.052115036, J=0.036869464
[479] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=1996, H=0.029726279, I=0.033247268, J=0.026594332
[480] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.067558438, I=0.081085104, J=0.055560821
[481] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.025172064, I=0.028918077, J=0.021907861
[482] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2001, H=0.687694481, I=0.707273972, J=0.667224765
[483] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2001, H=0.323977049, I=0.350655133, J=0.296864716
[484] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2001, H=0.042058067, I=0.049423838, J=0.03528585
[485] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2001, H=0.028751191, I=0.032203566, J=0.025668147
[486] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.068677523, I=0.081486872, J=0.056970732
[487] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.024782591, I=0.02835562, J=0.021617234
[488] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2002, H=0.68670209, I=0.706322763, J=0.665975528
[489] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2002, H=0.32120622, I=0.347947841, J=0.294130851
[490] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2003, H=0.041045287, I=0.04818479, J=0.034323976
[491] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2003, H=0.028198338, I=0.031591416, J=0.025167297
[492] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.070126051, I=0.083052184, J=0.058074275
[493] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.024459759, I=0.027934517, J=0.021333948
[494] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2002, H=0.041564215, I=0.048643813, J=0.034748721
[495] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2002, H=0.028486726, I=0.031932187, J=0.025408106
[496] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.069411756, I=0.08209167, J=0.057424575
[497] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.024635995, I=0.02815006, J=0.021488312
[498] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2003, H=0.685722785, I=0.704863534, J=0.665187972
[499] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2003, H=0.318269387, I=0.344983997, J=0.291382076
[500] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2005, H=0.040147904, I=0.046967141, J=0.033466549
[501] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2005, H=0.027675715, I=0.03108445, J=0.024681457
[502] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.070909299, I=0.083777804, J=0.058847288
[503] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.024081095, I=0.02746694, J=0.021024616
[504] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2005, H=0.683296651, I=0.702966828, J=0.662477909
[505] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2005, H=0.31233751, I=0.339165732, J=0.285497395
[506] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2010, H=0.671553162, I=0.690821306, J=0.650130843
[507] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2010, H=0.290084874, I=0.316584062, J=0.263127605
[508] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2010, H=0.038937193, I=0.046094118, J=0.032194671
[509] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2010, H=0.026373454, I=0.029747759, J=0.023485528
[510] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.069937494, I=0.083099619, J=0.057650314
[511] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.023159199, I=0.026437146, J=0.020146358
[512] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2011, H=0.038936676, I=0.046267563, J=0.032212567
[513] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2011, H=0.026206056, I=0.029551757, J=0.023321751
[514] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.069793825, I=0.083326812, J=0.057587189
[515] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.023106303, I=0.026340726, J=0.020058263
[516] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2011, H=0.670900262, I=0.690193096, J=0.649381328
[517] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2011, H=0.287588652, I=0.314129966, J=0.26073799
[518] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2013, H=0.669352812, I=0.68858581, J=0.647763618
[519] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2013, H=0.282641818, I=0.308742349, J=0.255976551
[520] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2013, H=0.039146466, I=0.046448858, J=0.032388578
[521] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2013, H=0.025881575, I=0.029212414, J=0.022923844
[522] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.069245378, I=0.082915127, J=0.057214563
[523] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.023094026, I=0.026409627, J=0.020128424
[524] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2014, H=0.668567317, I=0.688277704, J=0.64745978
[525] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2014, H=0.280258372, I=0.30572739, J=0.253875935
[526] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2014, H=0.039197514, I=0.046708557, J=0.032369354
[527] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2014, H=0.025714083, I=0.029087611, J=0.022743705
[528] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.068855522, I=0.082738984, J=0.056690811
[529] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.023074764, I=0.026514948, J=0.02009197
[530] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2015, H=0.667421776, I=0.687009272, J=0.646395141
[531] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2015, H=0.277814229, I=0.302871458, J=0.251737591
[532] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2015, H=0.039101541, I=0.046765221, J=0.032127032
[533] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2015, H=0.025540948, I=0.028908493, J=0.022653481
[534] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.068422614, I=0.082286065, J=0.056054229
[535] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.02300633, I=0.026503875, J=0.020041689
[536] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2016, H=0.665963259, I=0.685977031, J=0.645689115
[537] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2016, H=0.274879638, I=0.299697945, J=0.249462275
[538] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2016, H=0.038835041, I=0.046543545, J=0.031905359
[539] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2016, H=0.02529244, I=0.028610734, J=0.022328683
[540] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.06741207, I=0.081601132, J=0.054709199
[541] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.023040099, I=0.026689383, J=0.020050127
[542] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2019, H=0.659516141, I=0.679890955, J=0.638237282
[543] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Communicable, maternal, neonatal, and nutritional diseases" | F="Percent"
    G:J  entered values: G=2019, H=0.263735408, I=0.2881245, J=0.238173226
[544] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2019, H=0.03877033, I=0.047124891, J=0.031293192
[545] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Respiratory infections and tuberculosis" | F="Percent"
    G:J  entered values: G=2019, H=0.024537404, I=0.027914176, J=0.021631434
[546] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.066822559, I=0.082417521, J=0.053885443
[547] A="YLDs (Years Lived with Disability)" | B="Low SDI" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.023586505, I=0.027433267, J=0.020453829
[548] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.161778883, I=0.221077739, J=0.113219697
[549] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.10674014, I=0.141510079, J=0.077046982
[550] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.07982301, I=0.097723178, J=0.064865517
[551] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.02180962, I=0.024701569, J=0.018946378
[552] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.170528723, I=0.225072686, J=0.127671112
[553] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.095913477, I=0.124787861, J=0.071869642
[554] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.082163875, I=0.100606724, J=0.065855936
[555] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.022370459, I=0.025727361, J=0.01948062
[556] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.162970375, I=0.214710895, J=0.119626517
[557] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.09062676, I=0.118000462, J=0.068146278
[558] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.083991934, I=0.102510015, J=0.067057404
[559] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.022735511, I=0.025873934, J=0.019834223
[560] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.155236537, I=0.205263173, J=0.115126583
[561] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.085047408, I=0.109937935, J=0.064429342
[562] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.085975179, I=0.104127556, J=0.068720282
[563] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.023135836, I=0.02644866, J=0.020138921
[564] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.139373636, I=0.182650007, J=0.103278718
[565] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076095526, I=0.09705611, J=0.058417696
[566] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.089849791, I=0.109248836, J=0.072114859
[567] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.023921764, I=0.027244288, J=0.020781845
[568] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.108166741, I=0.146003174, J=0.078601478
[569] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.070458328, I=0.092653029, J=0.053228692
[570] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.097131675, I=0.117491599, J=0.078031316
[571] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.025385449, I=0.028867098, J=0.021967594
[572] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113397322, I=0.152606366, J=0.081187349
[573] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.073401651, I=0.096093556, J=0.054755584
[574] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.096152978, I=0.115635834, J=0.077885454
[575] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.025146775, I=0.028587948, J=0.021930822
[576] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.101464556, I=0.13824787, J=0.069625817
[577] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.07243416, I=0.095554503, J=0.053109965
[578] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.089659229, I=0.10911905, J=0.071650036
[579] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.024215059, I=0.02768415, J=0.021020568
[580] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.099351906, I=0.136574708, J=0.067675663
[581] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.072305455, I=0.095957746, J=0.052279863
[582] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.086246632, I=0.10561109, J=0.067558626
[583] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.02367007, I=0.027163758, J=0.020417378
[584] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.099691052, I=0.138935748, J=0.068462281
[585] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.072376227, I=0.097354769, J=0.051742683
[586] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.084780743, I=0.105841609, J=0.065993625
[587] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.023399381, I=0.026956878, J=0.020210672
[588] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.097860271, I=0.137554328, J=0.065481612
[589] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.071991358, I=0.097731848, J=0.05119007
[590] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.08504405, I=0.105422258, J=0.065838209
[591] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.023633428, I=0.027130897, J=0.020330293
[592] A="Deaths" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.102833419, I=0.145524702, J=0.068838742
[593] A="Deaths" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.072997811, I=0.099726968, J=0.05077567
[594] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.087861418, I=0.111695748, J=0.066617815
[595] A="YLDs (Years Lived with Disability)" | B="Malawi" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024777567, I=0.028572196, J=0.021130102
[596] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.124956822, I=0.165366272, J=0.08940159
[597] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.107766129, I=0.142464914, J=0.078595339
[598] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.06962381, I=0.087612999, J=0.053359805
[599] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.030426118, I=0.035547586, J=0.026035253
[600] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.113398296, I=0.144120407, J=0.084258446
[601] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.09401899, I=0.121965243, J=0.069631981
[602] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.06240874, I=0.079877268, J=0.048574216
[603] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.027811851, I=0.032489287, J=0.023868671
[604] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.110241281, I=0.13953352, J=0.081768754
[605] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.091437645, I=0.119604836, J=0.068129595
[606] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.062518268, I=0.080710817, J=0.048239353
[607] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.027418349, I=0.031971155, J=0.023565417
[608] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.107352275, I=0.134968229, J=0.080253465
[609] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.089027589, I=0.117907995, J=0.065795079
[610] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.062702503, I=0.080263183, J=0.048753085
[611] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.027000816, I=0.031302908, J=0.023119113
[612] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.102333435, I=0.127486515, J=0.077599782
[613] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080183858, I=0.106206504, J=0.059492187
[614] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.062971853, I=0.081001483, J=0.048626935
[615] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.026166039, I=0.030553856, J=0.022330042
[616] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.114360612, I=0.137657111, J=0.092126996
[617] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.083269377, I=0.107870745, J=0.063845372
[618] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.07139199, I=0.091843313, J=0.055563494
[619] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.025425449, I=0.029730315, J=0.021794122
[620] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113454755, I=0.138309115, J=0.090299263
[621] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.082710157, I=0.106349588, J=0.061944891
[622] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072243875, I=0.09318909, J=0.056288929
[623] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.02521327, I=0.029498692, J=0.021521681
[624] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.106839226, I=0.133410334, J=0.082060794
[625] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.079141741, I=0.103617295, J=0.059063951
[626] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.074083132, I=0.095507991, J=0.058023965
[627] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.02472548, I=0.028844968, J=0.021229085
[628] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.102817795, I=0.128967342, J=0.078283962
[629] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.077378161, I=0.101364719, J=0.057477681
[630] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.074685721, I=0.09675108, J=0.058065777
[631] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.024485706, I=0.028859982, J=0.020806942
[632] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.100200608, I=0.128030373, J=0.07568576
[633] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.075696417, I=0.09883813, J=0.055536317
[634] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.074940327, I=0.096452537, J=0.05799259
[635] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.024301692, I=0.0285668, J=0.020770018
[636] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.096074445, I=0.122435685, J=0.071652799
[637] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.073763695, I=0.098293502, J=0.053826839
[638] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.074383116, I=0.096050595, J=0.056576124
[639] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.024567848, I=0.028746211, J=0.02107349
[640] A="Deaths" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.08696615, I=0.113518861, J=0.063232488
[641] A="Deaths" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.067674511, I=0.091634317, J=0.047808561
[642] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.06343868, I=0.083693469, J=0.047498923
[643] A="YLDs (Years Lived with Disability)" | B="Pakistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024650257, I=0.028756987, J=0.020985703
[644] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.266453055, I=0.353275765, J=0.17478085
[645] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.161780387, I=0.225910713, J=0.101310025
[646] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.087664566, I=0.103970525, J=0.070788155
[647] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.021427779, I=0.025490728, J=0.017982766
[648] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.220636441, I=0.304897294, J=0.141599954
[649] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.126059318, I=0.171525068, J=0.082791841
[650] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.097609712, I=0.116638247, J=0.079428551
[651] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.020155889, I=0.023498621, J=0.016942299
[652] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.209950428, I=0.286395175, J=0.138575956
[653] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.120183172, I=0.160666519, J=0.081340916
[654] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.098931144, I=0.117421802, J=0.080326906
[655] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.020157276, I=0.023509055, J=0.017038726
[656] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.200329761, I=0.271170587, J=0.137638435
[657] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.112663344, I=0.147965634, J=0.078711214
[658] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.10002088, I=0.118832477, J=0.081157163
[659] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.020144219, I=0.023276745, J=0.017157519
[660] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.195693385, I=0.251128258, J=0.145919771
[661] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.109839742, I=0.137546958, J=0.083614013
[662] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.100906437, I=0.120506309, J=0.082322907
[663] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.020085692, I=0.023282236, J=0.017038859
[664] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.118060214, I=0.16160298, J=0.081839502
[665] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.074586511, I=0.098898159, J=0.053841527
[666] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.095510641, I=0.115673187, J=0.076176612
[667] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.019414387, I=0.022649387, J=0.016632821
[668] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.113455526, I=0.161516722, J=0.077884851
[669] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072221354, I=0.097500866, J=0.051071557
[670] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.094234906, I=0.112431866, J=0.076146049
[671] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.01927789, I=0.022392621, J=0.016408396
[672] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.104323854, I=0.158122724, J=0.06620386
[673] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.066983262, I=0.092614389, J=0.044427694
[674] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.091388911, I=0.1105976, J=0.072832516
[675] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.019002592, I=0.02207688, J=0.01629725
[676] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.111042993, I=0.167964324, J=0.068973065
[677] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.068443398, I=0.09510535, J=0.04484576
[678] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.090293338, I=0.11095038, J=0.071722378
[679] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.018889919, I=0.021859808, J=0.016242293
[680] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.108060465, I=0.171253056, J=0.065645071
[681] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.066910988, I=0.094121804, J=0.042969616
[682] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.089934598, I=0.111265605, J=0.070641906
[683] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.018877681, I=0.021964895, J=0.016098802
[684] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.101159186, I=0.164814929, J=0.060057059
[685] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.063728956, I=0.09129887, J=0.040252175
[686] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.090392036, I=0.111978226, J=0.070443434
[687] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.019260343, I=0.022341295, J=0.016509274
[688] A="Deaths" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.092390896, I=0.153556328, J=0.051828483
[689] A="Deaths" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.056884596, I=0.083583817, J=0.033955237
[690] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.091904941, I=0.117594636, J=0.070968819
[691] A="YLDs (Years Lived with Disability)" | B="Rwanda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.020539161, I=0.024129911, J=0.017511664
[692] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.101904803, I=0.164847565, J=0.054098044
[693] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.068213967, I=0.10063103, J=0.041954506
[694] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.077670361, I=0.097366031, J=0.060547815
[695] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.020510314, I=0.023898927, J=0.017357088
[696] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.075527573, I=0.117892568, J=0.042731575
[697] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.054065314, I=0.077155075, J=0.034165096
[698] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.072264398, I=0.090945452, J=0.055944107
[699] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.019728642, I=0.023096024, J=0.016693105
[700] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07100874, I=0.111026818, J=0.040378485
[701] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.05117451, I=0.073018, J=0.03303622
[702] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.073133486, I=0.091997068, J=0.057396038
[703] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.019914777, I=0.023189873, J=0.017010511
[704] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.065004234, I=0.102018964, J=0.036728937
[705] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.047602816, I=0.067271864, J=0.03079526
[706] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.074106752, I=0.093612622, J=0.057671017
[707] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.020145009, I=0.023289441, J=0.017056434
[708] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.06121077, I=0.095290408, J=0.035030698
[709] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.046401562, I=0.064487836, J=0.030828654
[710] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.076496263, I=0.095907779, J=0.059298767
[711] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.020625348, I=0.023974028, J=0.017557389
[712] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.054180635, I=0.082406555, J=0.032288109
[713] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.045353805, I=0.061215278, J=0.031072247
[714] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.075648428, I=0.09472847, J=0.060223492
[715] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.020280375, I=0.023673413, J=0.01745217
[716] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.055303262, I=0.083315486, J=0.033165937
[717] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.046258731, I=0.063227992, J=0.031749614
[718] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.075951167, I=0.094163077, J=0.061257539
[719] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.020237062, I=0.023497231, J=0.017511874
[720] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.068523288, I=0.104515319, J=0.042326109
[721] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.054841219, I=0.075667744, J=0.038359788
[722] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.078244492, I=0.097556276, J=0.062248519
[723] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.020291178, I=0.023611906, J=0.017601655
[724] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.0719084, I=0.106309744, J=0.044375743
[725] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.057546268, I=0.079317778, J=0.040097445
[726] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.079226298, I=0.098567981, J=0.063201643
[727] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.02031247, I=0.023512857, J=0.017543665
[728] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.068257959, I=0.105963022, J=0.040441823
[729] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.056392769, I=0.078939153, J=0.039043582
[730] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.079311679, I=0.100141627, J=0.062812927
[731] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.020232018, I=0.023455383, J=0.017339252
[732] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.063434577, I=0.098825497, J=0.036982787
[733] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.054418343, I=0.077532562, J=0.037140677
[734] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.075732814, I=0.095309379, J=0.060317501
[735] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.020049929, I=0.023188911, J=0.017323145
[736] A="Deaths" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.051793404, I=0.08336864, J=0.028895467
[737] A="Deaths" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.048291682, I=0.07081211, J=0.031069871
[738] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.08474427, I=0.105771321, J=0.065692898
[739] A="YLDs (Years Lived with Disability)" | B="Uganda" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.022547719, I=0.026408449, J=0.019337969
[740] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.067925536, I=0.075758399, J=0.060896821
[741] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.014405228, I=0.016580971, J=0.012456326
[742] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.047863916, I=0.060672374, J=0.037788284
[743] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.012799849, I=0.01493757, J=0.01083831
[744] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.023110669, I=0.026504409, J=0.020033612
[745] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.003906327, I=0.004560273, J=0.003318902
[746] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.042940593, I=0.054167961, J=0.033536357
[747] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.012813877, I=0.015114344, J=0.010784681
[748] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.01853602, I=0.021287584, J=0.015979482
[749] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.003006903, I=0.003533269, J=0.002536845
[750] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.039784035, I=0.050207989, J=0.031511433
[751] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.012725056, I=0.015025536, J=0.010619018
[752] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.014866181, I=0.017244032, J=0.012742723
[753] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.002360899, I=0.002784859, J=0.001997934
[754] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.036241817, I=0.045800841, J=0.028630198
[755] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.012672443, I=0.01496409, J=0.010632533
[756] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.010713465, I=0.012499673, J=0.009083492
[757] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.001626285, I=0.001933101, J=0.001360372
[758] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.031776405, I=0.041010002, J=0.02449067
[759] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.012781917, I=0.01520372, J=0.010592599
[760] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.009082664, I=0.010748406, J=0.00767441
[761] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.001307495, I=0.001599619, J=0.001083875
[762] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.031826522, I=0.041545804, J=0.02377485
[763] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.013973765, I=0.016685394, J=0.011517154
[764] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.008942305, I=0.010491726, J=0.007597651
[765] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.001240041, I=0.00149961, J=0.001041218
[766] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.031786181, I=0.041432718, J=0.023399655
[767] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.014040039, I=0.016762185, J=0.011695843
[768] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.008133311, I=0.009489959, J=0.006852762
[769] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.001070321, I=0.001290531, J=0.000896636
[770] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.031591749, I=0.041721393, J=0.022889017
[771] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.014078455, I=0.016790888, J=0.011694529
[772] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.00758965, I=0.008908265, J=0.006361135
[773] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.000984511, I=0.001182504, J=0.000819109
[774] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.031618417, I=0.042121545, J=0.023104343
[775] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.014124146, I=0.016835857, J=0.011753949
[776] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.007686538, I=0.009141472, J=0.006386677
[777] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.000960235, I=0.001159829, J=0.00079065
[778] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.031828223, I=0.042778031, J=0.022482149
[779] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.01420081, I=0.016959749, J=0.011797567
[780] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.007841754, I=0.009451285, J=0.006524133
[781] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.00094138, I=0.001152461, J=0.000779012
[782] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.033565093, I=0.045267987, J=0.023993042
[783] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.014526193, I=0.017251416, J=0.012137861
[784] A="Deaths" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.007869972, I=0.01006477, J=0.006241748
[785] A="Deaths" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.000828367, I=0.001034369, J=0.000671697
[786] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.035604457, I=0.048446034, J=0.025516153
[787] A="YLDs (Years Lived with Disability)" | B="Uzbekistan" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.014598322, I=0.017613885, J=0.012192362
[788] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.152181872, I=0.21802433, J=0.098345505
[789] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.093091213, I=0.128919616, J=0.061423529
[790] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.085598793, I=0.101238828, J=0.069761501
[791] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.024397538, I=0.027573224, J=0.02124355
[792] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.197591126, I=0.262834296, J=0.145873573
[793] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.100471114, I=0.129783917, J=0.074510371
[794] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076184617, I=0.09321304, J=0.06112181
[795] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.023686533, I=0.02720178, J=0.020479667
[796] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.158042056, I=0.225268659, J=0.106178246
[797] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.081232922, I=0.110300086, J=0.05578726
[798] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.077206966, I=0.094862157, J=0.061743125
[799] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.024000729, I=0.027490091, J=0.020897581
[800] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.157914069, I=0.222670958, J=0.108048851
[801] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.080088522, I=0.107576737, J=0.057047541
[802] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.078575103, I=0.095996537, J=0.062729461
[803] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.024365115, I=0.027929018, J=0.02114458
[804] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.15946359, I=0.217811126, J=0.111893256
[805] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080851238, I=0.107141155, J=0.058962479
[806] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.080972899, I=0.099445762, J=0.064635627
[807] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.024798561, I=0.028517772, J=0.021206623
[808] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.128916785, I=0.170346802, J=0.093233903
[809] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.075069478, I=0.09881087, J=0.057401647
[810] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.074750307, I=0.092386374, J=0.059508801
[811] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.023238886, I=0.026686606, J=0.019964924
[812] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.129939715, I=0.173898654, J=0.093837538
[813] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.074176966, I=0.097677103, J=0.056273813
[814] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.072879605, I=0.08939886, J=0.058182193
[815] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.022741235, I=0.025990382, J=0.019713442
[816] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.130318866, I=0.177067406, J=0.091744679
[817] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.072241662, I=0.094271423, J=0.054686251
[818] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.068580146, I=0.085010272, J=0.054214253
[819] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.021549366, I=0.024848617, J=0.018594287
[820] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.132103561, I=0.179436546, J=0.094096057
[821] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.071274441, I=0.093399068, J=0.053056881
[822] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.066862274, I=0.083841628, J=0.052268698
[823] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.020999542, I=0.024129705, J=0.018083543
[824] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.133545092, I=0.181484853, J=0.09492289
[825] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.07041716, I=0.092361674, J=0.051601182
[826] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.065743622, I=0.082655656, J=0.050928551
[827] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.020639222, I=0.023827617, J=0.017539391
[828] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.138224573, I=0.186366419, J=0.09729164
[829] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.07022123, I=0.093020592, J=0.051604453
[830] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.06519853, I=0.082746104, J=0.050441925
[831] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.020425102, I=0.023509994, J=0.017406767
[832] A="Deaths" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.123547239, I=0.169560572, J=0.083840362
[833] A="Deaths" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.061825824, I=0.085632593, J=0.044883785
[834] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.071430956, I=0.091100638, J=0.054930315
[835] A="YLDs (Years Lived with Disability)" | B="Zambia" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.021480939, I=0.02480867, J=0.018516177
[836] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.042950501, I=0.065679758, J=0.025797698
[837] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.027276064, I=0.042104325, J=0.01410412
[838] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.081674032, I=0.101901682, J=0.06277384
[839] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=1996, H=0.019616594, I=0.022889393, J=0.016752851
[840] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.041690857, I=0.064091161, J=0.024600137
[841] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.02193928, I=0.031599911, J=0.012276723
[842] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.076766068, I=0.094195438, J=0.060691107
[843] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2001, H=0.017871386, I=0.020418995, J=0.015454643
[844] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.045244903, I=0.067309093, J=0.028570177
[845] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.022324316, I=0.031797515, J=0.013545309
[846] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.07670747, I=0.093804034, J=0.061138748
[847] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2002, H=0.017870188, I=0.020458027, J=0.01547195
[848] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.040159466, I=0.062999131, J=0.023472845
[849] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.02141117, I=0.030701657, J=0.013104999
[850] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.076884615, I=0.094236053, J=0.06116911
[851] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2003, H=0.017957318, I=0.020481464, J=0.015514168
[852] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.04088886, I=0.064329096, J=0.024088864
[853] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.023269716, I=0.032883653, J=0.014779032
[854] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.078715418, I=0.095680256, J=0.062510588
[855] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2005, H=0.018385164, I=0.021103446, J=0.015788102
[856] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.05380122, I=0.086269413, J=0.032182697
[857] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.035878294, I=0.049946033, J=0.024045868
[858] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.095248985, I=0.115348622, J=0.076529002
[859] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2010, H=0.02180574, I=0.025028366, J=0.018920739
[860] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.061323878, I=0.097082764, J=0.036776989
[861] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.040349559, I=0.055609757, J=0.026892677
[862] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.095620267, I=0.114445847, J=0.076959314
[863] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2011, H=0.022189618, I=0.025312865, J=0.019290272
[864] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.060416534, I=0.100340388, J=0.035208718
[865] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.04165454, I=0.056931483, J=0.026574675
[866] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.095501174, I=0.116059745, J=0.0754505
[867] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2013, H=0.022770446, I=0.026174632, J=0.019757396
[868] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.055881244, I=0.097199725, J=0.031354265
[869] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.040364499, I=0.055234119, J=0.0251987
[870] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.095492923, I=0.117723595, J=0.075357241
[871] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2014, H=0.022921558, I=0.026488842, J=0.019924739
[872] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.054868134, I=0.09626832, J=0.029829866
[873] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.03984316, I=0.054460543, J=0.024287616
[874] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.096443178, I=0.120677388, J=0.074578596
[875] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2015, H=0.023165535, I=0.026559163, J=0.020013433
[876] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.055037272, I=0.096913652, J=0.030695065
[877] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.039743121, I=0.054031654, J=0.023887746
[878] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.097858504, I=0.122122072, J=0.075958272
[879] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2016, H=0.023621725, I=0.027132305, J=0.0205038
[880] A="Deaths" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.050063108, I=0.09172966, J=0.027100263
[881] A="Deaths" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.038231293, I=0.052517727, J=0.022503298
[882] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="Under 5" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.100250146, I=0.127507595, J=0.076275232
[883] A="YLDs (Years Lived with Disability)" | B="Zimbabwe" | C="Both" | D="All Ages" | E="Enteric infections" | F="Percent"
    G:J  entered values: G=2019, H=0.024508313, I=0.028457904, J=0.021200463
[885] A="UN IGME raw data (for Uduma countries of operation and Kremer et al.)" [note]
[886] A="Geographic area" | B="Indicator" | C="Cause of death" | D="Sex" | E="Age group" | F="SERIES_NAME" | G="Unit of measure" | H="TIME_PERIOD" | I="OBS_VALUE" | J="LOWER_BOUND" | K="UPPER_BOUND"
[887] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2000, I=0.07076, J=0.06129, K=0.08075
[888] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2001, I=0.06628, J=0.05751, K=0.07661
[889] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2002, I=0.06924, J=0.06009, K=0.07976
[890] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2003, I=0.07262, J=0.06359, K=0.08361
[891] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2004, I=0.08447, J=0.07395, K=0.09641
[892] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2005, I=0.09038, J=0.07947, K=0.10357
[893] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2006, I=0.09543, J=0.08374, K=0.10838
[894] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2007, I=0.08878, J=0.07758, K=0.10087
[895] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2008, I=0.07649, J=0.06557, K=0.08778
[896] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2009, I=0.07063, J=0.05952, K=0.08236
[897] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2010, I=0.06801, J=0.05764, K=0.08075
[898] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2011, I=0.07123, J=0.06003, K=0.08364
[899] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2012, I=0.0701, J=0.05798, K=0.08354
[900] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2013, I=0.08486, J=0.06818, K=0.10376
[901] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2014, I=0.09024, J=0.07096, K=0.11407
[902] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2015, I=0.10201, J=0.0789, K=0.13307
[903] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2016, I=0.10911, J=0.08151, K=0.14555
[904] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2017, I=0.1083, J=0.07801, K=0.14948
[905] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2018, I=0.1031, J=0.07102, K=0.14784
[906] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2019, I=0.10162, J=0.06844, K=0.15042
[907] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2020, I=0.09624, J=0.06294, K=0.14988
[908] A="Burkina Faso" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2021, I=0.09191, J=0.05755, K=0.14827
[909] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2000, I=0.12359, J=0.11173, K=0.1366
[910] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2001, I=0.11766, J=0.106, K=0.13026
[911] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2002, I=0.10319, J=0.0929, K=0.11542
[912] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2003, I=0.09848, J=0.08831, K=0.10947
[913] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2004, I=0.08914, J=0.07986, K=0.09897
[914] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2005, I=0.09795, J=0.08812, K=0.10822
[915] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2006, I=0.09373, J=0.08424, K=0.10406
[916] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2007, I=0.08849, J=0.07948, K=0.09873
[917] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2008, I=0.08368, J=0.07499, K=0.09308
[918] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2009, I=0.09078, J=0.08124, K=0.10156
[919] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2010, I=0.08928, J=0.07987, K=0.09937
[920] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2011, I=0.08041, J=0.0718, K=0.08975
[921] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2012, I=0.08107, J=0.07213, K=0.09025
[922] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2013, I=0.06581, J=0.05802, K=0.07448
[923] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2014, I=0.06208, J=0.05502, K=0.06956
[924] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2015, I=0.06059, J=0.05346, K=0.06844
[925] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2016, I=0.07287, J=0.06444, K=0.08194
[926] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2017, I=0.07748, J=0.06816, K=0.08775
[927] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2018, I=0.0795, J=0.06954, K=0.09141
[928] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2019, I=0.07911, J=0.06808, K=0.09217
[929] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2020, I=0.07601, J=0.06459, K=0.08975
[930] A="Bangladesh" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2021, I=0.07424, J=0.06126, K=0.08909
[931] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2000, I=0.08473, J=0.07374, K=0.09768
[932] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2001, I=0.07869, J=0.06846, K=0.09198
[933] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2002, I=0.07373, J=0.063, K=0.08503
[934] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2003, I=0.06734, J=0.05755, K=0.07778
[935] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2004, I=0.0589, J=0.04983, K=0.0685
[936] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2005, I=0.06776, J=0.05761, K=0.07822
[937] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2006, I=0.06959, J=0.05955, K=0.0808
[938] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2007, I=0.07266, J=0.06156, K=0.08495
[939] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2008, I=0.06019, J=0.05062, K=0.07111
[940] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2009, I=0.0613, J=0.05087, K=0.07277
[941] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2010, I=0.06111, J=0.05068, K=0.0731
[942] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2011, I=0.0776, J=0.06479, K=0.09211
[943] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2012, I=0.09684, J=0.08099, K=0.1138
[944] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2013, I=0.10896, J=0.09068, K=0.12918
[945] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2014, I=0.12445, J=0.10267, K=0.1511
[946] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2015, I=0.13229, J=0.10764, K=0.16245
[947] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2016, I=0.1253, J=0.09991, K=0.15648
[948] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2017, I=0.11537, J=0.09055, K=0.14732
[949] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2018, I=0.10483, J=0.08018, K=0.13565
[950] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2019, I=0.09878, J=0.07337, K=0.13056
[951] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2020, I=0.09694, J=0.06899, K=0.13235
[952] A="Côte d'Ivoire" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2021, I=0.09435, J=0.06406, K=0.13415
[953] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2000, I=0.11757, J=0.10329, K=0.13163
[954] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2001, I=0.11039, J=0.09688, K=0.12406
[955] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2002, I=0.10698, J=0.09363, K=0.11972
[956] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2003, I=0.10234, J=0.08922, K=0.11647
[957] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2004, I=0.09845, J=0.08591, K=0.11101
[958] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2005, I=0.10474, J=0.09107, K=0.11792
[959] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2006, I=0.10018, J=0.08747, K=0.11438
[960] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2007, I=0.10273, J=0.08926, K=0.11731
[961] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2008, I=0.09372, J=0.08117, K=0.10645
[962] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2009, I=0.09301, J=0.07987, K=0.10695
[963] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2010, I=0.0873, J=0.07432, K=0.10102
[964] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2011, I=0.09108, J=0.07632, K=0.10626
[965] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2012, I=0.09304, J=0.07741, K=0.10915
[966] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2013, I=0.0983, J=0.08031, K=0.11656
[967] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2014, I=0.10444, J=0.08344, K=0.12683
[968] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2015, I=0.10043, J=0.07841, K=0.12381
[969] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2016, I=0.09736, J=0.07354, K=0.12226
[970] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2017, I=0.09658, J=0.07074, K=0.12343
[971] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2018, I=0.09467, J=0.06714, K=0.12655
[972] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2019, I=0.09108, J=0.06149, K=0.12767
[973] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2020, I=0.08705, J=0.05737, K=0.12797
[974] A="Guatemala" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2021, I=0.08421, J=0.0525, K=0.13212
[975] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2000, I=0.10826, J=0.09785, K=0.11794
[976] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2001, I=0.10811, J=0.09884, K=0.11718
[977] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2002, I=0.10779, J=0.09256, K=0.11883
[978] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2003, I=0.10644, J=0.09668, K=0.11567
[979] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2004, I=0.10536, J=0.09575, K=0.11477
[980] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2005, I=0.0973, J=0.08877, K=0.10595
[981] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2006, I=0.10108, J=0.09213, K=0.11085
[982] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2007, I=0.09682, J=0.08844, K=0.10654
[983] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2008, I=0.09361, J=0.08574, K=0.10425
[984] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2009, I=0.08943, J=0.08183, K=0.09954
[985] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2010, I=0.0862, J=0.07887, K=0.09543
[986] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2011, I=0.08253, J=0.07484, K=0.09144
[987] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2012, I=0.0789, J=0.07143, K=0.08676
[988] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2013, I=0.07608, J=0.06864, K=0.08347
[989] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2014, I=0.07288, J=0.06595, K=0.0802
[990] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2015, I=0.07073, J=0.06381, K=0.07844
[991] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2016, I=0.06639, J=0.05958, K=0.07358
[992] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2017, I=0.06351, J=0.05413, K=0.06986
[993] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2018, I=0.05964, J=0.05298, K=0.06734
[994] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2019, I=0.05758, J=0.05082, K=0.06597
[995] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2020, I=0.05484, J=0.04768, K=0.06356
[996] A="India" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2021, I=0.05619, J=0.048, K=0.06627
[997] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2000, I=0.12323, J=0.09467, K=0.14243
[998] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2001, I=0.11656, J=0.09068, K=0.13514
[999] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2002, I=0.12469, J=0.09797, K=0.1434
[1000] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2003, I=0.12489, J=0.09984, K=0.14329
[1001] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2004, I=0.12291, J=0.0984, K=0.1414
[1002] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2005, I=0.11368, J=0.0912, K=0.131
[1003] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2006, I=0.10707, J=0.08633, K=0.12421
[1004] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2007, I=0.11264, J=0.09119, K=0.12966
[1005] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2008, I=0.10471, J=0.08633, K=0.11997
[1006] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2009, I=0.10299, J=0.08613, K=0.11799
[1007] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2010, I=0.10212, J=0.08599, K=0.11801
[1008] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2011, I=0.10749, J=0.09145, K=0.12342
[1009] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2012, I=0.10054, J=0.08463, K=0.11587
[1010] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2013, I=0.09641, J=0.08066, K=0.11263
[1011] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2014, I=0.09124, J=0.07564, K=0.10708
[1012] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2015, I=0.08147, J=0.06775, K=0.09671
[1013] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2016, I=0.07855, J=0.06472, K=0.0944
[1014] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2017, I=0.07968, J=0.0642, K=0.09907
[1015] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2018, I=0.07573, J=0.05982, K=0.09498
[1016] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2019, I=0.0735, J=0.05672, K=0.09576
[1017] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2020, I=0.07188, J=0.05442, K=0.09596
[1018] A="Kenya" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2021, I=0.06946, J=0.0507, K=0.09567
[1019] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2000, I=0.15343, J=0.14008, K=0.17063
[1020] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2001, I=0.1536, J=0.14047, K=0.17072
[1021] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2002, I=0.15481, J=0.14141, K=0.17164
[1022] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2003, I=0.13935, J=0.12685, K=0.1548
[1023] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2004, I=0.1349, J=0.12281, K=0.15082
[1024] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2005, I=0.12624, J=0.11388, K=0.14074
[1025] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2006, I=0.12764, J=0.11592, K=0.14168
[1026] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2007, I=0.14247, J=0.1283, K=0.15848
[1027] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2008, I=0.13313, J=0.11989, K=0.14689
[1028] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2009, I=0.14015, J=0.12661, K=0.15691
[1029] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2010, I=0.13304, J=0.11912, K=0.14835
[1030] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2011, I=0.13352, J=0.11771, K=0.15041
[1031] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2012, I=0.11692, J=0.10271, K=0.13194
[1032] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2013, I=0.11449, J=0.09936, K=0.1286
[1033] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2014, I=0.11251, J=0.09679, K=0.12846
[1034] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2015, I=0.12463, J=0.10639, K=0.14431
[1035] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2016, I=0.12428, J=0.10417, K=0.14415
[1036] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2017, I=0.12736, J=0.10567, K=0.14869
[1037] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2018, I=0.12543, J=0.10197, K=0.14843
[1038] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2019, I=0.12514, J=0.10031, K=0.15335
[1039] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2020, I=0.12154, J=0.09322, K=0.15361
[1040] A="Mali" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2021, I=0.11448, J=0.08454, K=0.14967
[1041] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2000, I=0.06583, J=0.02747, K=0.099
[1042] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2001, I=0.06472, J=0.02798, K=0.0973
[1043] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2002, I=0.06466, J=0.02825, K=0.09644
[1044] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2003, I=0.06581, J=0.02737, K=0.09732
[1045] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2004, I=0.06844, J=0.02879, K=0.09639
[1046] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2005, I=0.07144, J=0.03227, K=0.09729
[1047] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2006, I=0.07485, J=0.03554, K=0.09932
[1048] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2007, I=0.06928, J=0.03265, K=0.09649
[1049] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2008, I=0.08801, J=0.05283, K=0.11607
[1050] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2009, I=0.08509, J=0.05377, K=0.10975
[1051] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2010, I=0.08016, J=0.05309, K=0.10111
[1052] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2011, I=0.08288, J=0.05968, K=0.10266
[1053] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2012, I=0.08427, J=0.06527, K=0.10081
[1054] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2013, I=0.08993, J=0.07078, K=0.10774
[1055] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2014, I=0.08215, J=0.06233, K=0.09894
[1056] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2015, I=0.07961, J=0.05966, K=0.09841
[1057] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2016, I=0.07545, J=0.05615, K=0.09502
[1058] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2017, I=0.07061, J=0.04716, K=0.09394
[1059] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2018, I=0.07564, J=0.05007, K=0.10596
[1060] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2019, I=0.07404, J=0.04539, K=0.11052
[1061] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2020, I=0.06859, J=0.0359, K=0.11019
[1062] A="Zimbabwe" | B="Fraction" | C="Diarrhea" | D="Total" | E="Under 5 years" | F="CA CODE" | G="%"
    H:K  entered values: H=2021, I=0.07263, J=0.0391, K=0.11685
[1064] A="GBD 2021 raw estimates (for Kremer et al.)" [note]
[1066] A="Condition" | B="Sex" | C="Age" | D="Location" | E="Measure" | F="Unit" | G="Forecast Scenario" | H="Year" | I="Value" | J="Lower" | K="Upper" | L="Data Suite"
[1067] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=18477.04353, J=16337.68634, K=20985.64841
[1068] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=3313.139805, J=2913.798665, K=3789.283814
[1069] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=332659.5368, J=304716.1862, K=365336.1161
[1070] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=22485.88397, J=17055.8578, K=30199.46597
[1071] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=1948037.112, J=1710369.851, K=2207293.282
[1072] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=326712.4166, J=261776.6892, K=404146.876
[1073] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=97300.78482, J=86761.02715, K=108534.5066
[1074] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=16002.41369, J=10692.95651, K=20100.32928
[1075] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=30868.56873, J=28383.14483, K=33480.20519
[1076] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2001, I=2493.318133, J=1845.656238, K=3247.976655
[1077] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=17708.26408, J=15450.33132, K=20146.10223
[1078] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=3153.098694, J=2754.458572, K=3626.643483
[1079] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=318172.746, J=289974.1102, K=351106.0831
[1080] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=20676.98605, J=15451.03633, K=27673.14732
[1081] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=1884689.391, J=1651392.458, K=2123304.139
[1082] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=309474.5173, J=247075.6985, K=385830.6823
[1083] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=95919.62563, J=85343.56681, K=107161.1659
[1084] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=15917.19496, J=10676.29033, K=19992.27506
[1085] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=31452.61722, J=28925.03313, K=34121.87996
[1086] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2002, I=2752.01028, J=2101.693495, K=3536.266412
[1087] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=16616.8193, J=14445.36457, K=18861.82074
[1088] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=2888.482796, J=2510.672742, K=3370.883451
[1089] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=303830.6886, J=277193.6847, K=334416.4706
[1090] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=19084.40756, J=14157.91599, K=25406.06795
[1091] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=1831408.406, J=1603484.301, K=2075248.004
[1092] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=290470.5628, J=226889.3906, K=360299.5327
[1093] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=94117.31315, J=83805.38549, K=105826.4104
[1094] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=16251.26472, J=10793.65329, K=20632.62631
[1095] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=31763.26312, J=29107.10708, K=34446.78735
[1096] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2003, I=2748.889973, J=2052.900867, K=3565.770197
[1097] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=15754.59946, J=13758.01168, K=17904.81842
[1098] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=2628.549932, J=2263.722353, K=3047.636244
[1099] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=289641.1144, J=263292.9141, K=319030.2432
[1100] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=17900.96265, J=13246.04238, K=23689.44215
[1101] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=1792680.045, J=1568133.39, K=2055196.818
[1102] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=271888.8317, J=213401.747, K=335455.8067
[1103] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=92222.55327, J=81216.9017, K=104013.9366
[1104] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=16125.78259, J=11082.79398, K=20613.10355
[1105] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=32219.40265, J=29525.18068, K=34830.75512
[1106] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2004, I=2764.813618, J=2076.327038, K=3595.542511
[1107] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=15061.63615, J=13082.55752, K=17041.50163
[1108] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=2460.978224, J=2107.663761, K=2823.193056
[1109] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=274933.4465, J=249900.5817, K=303514.6788
[1110] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=16591.98248, J=12158.91525, K=22310.19322
[1111] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=1743274.385, J=1526085.549, K=1983825.056
[1112] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=257997.8632, J=200137.0646, K=324734.0641
[1113] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=90113.98433, J=78664.64283, K=102447.2233
[1114] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=16234.0499, J=11164.44142, K=20698.2122
[1115] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=32787.48555, J=29942.4813, K=35602.8292
[1116] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2005, I=2957.897893, J=2219.423909, K=3840.428283
[1117] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=14249.45062, J=12337.1486, K=16276.7913
[1118] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=2204.205991, J=1859.649138, K=2580.962192
[1119] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=260272.2443, J=234985.9153, K=287669.2407
[1120] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=15508.66073, J=11133.69197, K=20780.92222
[1121] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=1689585.524, J=1472621.415, K=1926182.488
[1122] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=245152.934, J=187494.4287, K=318181.515
[1123] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=88094.2664, J=76490.85698, K=101119.8228
[1124] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=16103.3885, J=11321.51204, K=20604.59839
[1125] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=33402.31607, J=30578.79863, K=36225.77673
[1126] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2006, I=3115.414419, J=2344.259171, K=4039.482981
[1127] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=13579.8515, J=11654.77932, K=15663.99919
[1128] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=2109.852717, J=1774.845549, K=2495.975436
[1129] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=246354.4404, J=221513.8697, K=272560.3694
[1130] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=15151.44479, J=10975.13821, K=20476.45614
[1131] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=1640273.904, J=1405931.105, K=1894109.118
[1132] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=232383.3514, J=175595.6938, K=301907.7553
[1133] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=85397.76182, J=73766.56299, K=98421.28847
[1134] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=16246.26901, J=11617.26125, K=20670.54648
[1135] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=33835.34651, J=31038.92184, K=36827.31704
[1136] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2007, I=2992.557983, J=2218.926045, K=3916.342161
[1137] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=13000.99061, J=11081.93838, K=15071.85922
[1138] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=1982.326763, J=1648.361743, K=2363.623881
[1139] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=230849.2114, J=206969.5051, K=255917.9839
[1140] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=13964.69462, J=10001.85576, K=19254.56059
[1141] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=1590791.601, J=1370024.951, K=1841488.536
[1142] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=219212.8776, J=166397.3108, K=282696.6479
[1143] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=82608.23317, J=70856.81924, K=95981.93238
[1144] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=15697.22028, J=11348.66976, K=19893.54537
[1145] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=35844.94319, J=32907.42134, K=39090.70686
[1146] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2008, I=4949.961894, J=4101.189366, K=5933.627993
[1147] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=12509.34856, J=10550.14883, K=14665.7805
[1148] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=1777.202409, J=1459.566775, K=2146.982512
[1149] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=215147.5238, J=192487.5825, K=240357.8612
[1150] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=12807.66819, J=9037.070204, K=17921.01124
[1151] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=1527818.691, J=1316234.907, K=1743475.028
[1152] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=205674.6836, J=155842.3939, K=265799.8734
[1153] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=80425.7479, J=69109.50911, K=94019.76495
[1154] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=15551.57721, J=11566.80052, K=19484.54725
[1155] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=36657.91419, J=33587.28959, K=40221.31951
[1156] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2009, I=5625.987284, J=4755.792999, K=6591.557642
[1157] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=12144.15786, J=10355.73384, K=14353.39247
[1158] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=1705.801743, J=1406.985064, K=2060.001649
[1159] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=202689.0402, J=179209.7143, K=228781.8397
[1160] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=11772.49075, J=8285.403728, K=16711.66327
[1161] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=1460500.757, J=1255829.645, K=1678979.844
[1162] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=191701.0617, J=145240.9847, K=248436.8935
[1163] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=77676.83565, J=65819.47763, K=90833.60214
[1164] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=15397.36707, J=11737.99957, K=19117.40351
[1165] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=34236.35686, J=31159.62546, K=37892.18311
[1166] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2010, I=3455.241934, J=2598.315375, K=4446.538354
[1167] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=11824.27431, J=10023.66365, K=13758.62395
[1168] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=1652.21463, J=1362.051615, K=1963.038239
[1169] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=192853.5127, J=169904.5342, K=219452.8736
[1170] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=11083.50499, J=7881.597296, K=15541.14845
[1171] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=1392834.16, J=1197166.37, K=1603936.617
[1172] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=175587.9649, J=130790.7679, K=225642.2683
[1173] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=74869.1358, J=62982.19792, K=87029.39546
[1174] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=14855.79974, J=11457.60441, K=18397.27876
[1175] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=33135.29165, J=29767.22626, K=36863.31466
[1176] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2011, I=3640.529806, J=2757.33686, K=4648.613004
[1177] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=11602.80398, J=9905.469179, K=13457.78675
[1178] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=1613.548471, J=1327.510709, K=1925.686615
[1179] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=176991.2005, J=154809.3982, K=201212.8986
[1180] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=10095.71928, J=7048.535887, K=14296.73831
[1181] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=1328038.524, J=1117075.823, K=1534788.945
[1182] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=160230.2364, J=119316.1117, K=205513.7157
[1183] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=72290.52334, J=60693.78243, K=84531.10236
[1184] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=13910.23696, J=10709.04955, K=17288.88202
[1185] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=31373.41946, J=28075.84316, K=35014.30905
[1186] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2012, I=3464.39794, J=2598.970147, K=4421.153516
[1187] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=11421.24947, J=9678.925435, K=13380.13286
[1188] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=1534.107757, J=1280.647336, K=1836.828884
[1189] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=162063.5138, J=140339.9637, K=185721.495
[1190] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=9480.360078, J=6493.023905, K=13426.06821
[1191] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=1272474.321, J=1076824.363, K=1477996.387
[1192] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=148127.5903, J=111439.2923, K=194394.743
[1193] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=69480.0465, J=58306.89501, K=81394.60718
[1194] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=12905.78619, J=9899.112369, K=16194.48814
[1195] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=30117.03584, J=26764.14438, K=33854.95841
[1196] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2013, I=3135.107715, J=2348.000689, K=4027.396944
[1197] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=11257.31505, J=9552.335008, K=13187.36846
[1198] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=1531.244258, J=1269.824587, K=1832.039193
[1199] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=148996.6164, J=127181.0455, K=172763.1541
[1200] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=8869.155754, J=6125.989448, K=12562.29125
[1201] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=1194767.418, J=1020875.865, K=1405838.714
[1202] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=131306.35, J=99042.72803, K=175446.2139
[1203] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=66401.44342, J=55629.88798, K=77698.53606
[1204] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=11270.14711, J=8761.325202, K=14044.06575
[1205] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=29305.73171, J=25842.15451, K=33055.64489
[1206] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2014, I=2607.05148, J=1800.380837, K=3458.388289
[1207] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=11160.73995, J=9428.535411, K=13131.51596
[1208] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=1472.90463, J=1217.962306, K=1757.249524
[1209] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=137786.7312, J=116539.7703, K=161805.2071
[1210] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=8739.114494, J=6132.139065, K=12359.9444
[1211] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=1138564.272, J=961303.9245, K=1348568.092
[1212] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=116652.9299, J=86647.68799, K=155164.0976
[1213] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=62959.64185, J=52699.39595, K=74550.06848
[1214] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=10283.09753, J=7961.323382, K=12888.34142
[1215] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=28558.46831, J=24842.90223, K=32391.52366
[1216] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2015, I=2450.579312, J=1593.630472, K=3337.408372
[1217] A="All causes" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=11020.31958, J=9250.470678, K=13001.82028
[1218] A="Enteric infections" | B="Both" | C="Under 5" | D="Guatemala" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=1493.47249, J=1233.338722, K=1766.020438
[1219] A="All causes" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=130102.9893, J=109231.6796, K=153448.6695
[1220] A="Enteric infections" | B="Both" | C="Under 5" | D="Bangladesh" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=8356.050872, J=5734.170339, K=11961.91433
[1221] A="All causes" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=1048796.181, J=874660.5326, K=1239552.319
[1222] A="Enteric infections" | B="Both" | C="Under 5" | D="India" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=103199.0369, J=75365.16507, K=137707.9125
[1223] A="All causes" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=59673.06599, J=48937.70579, K=70765.00345
[1224] A="Enteric infections" | B="Both" | C="Under 5" | D="Kenya" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=9376.46379, J=7220.196476, K=11788.39899
[1225] A="All causes" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=27552.86795, J=23684.3007, K=31597.56107
[1226] A="Enteric infections" | B="Both" | C="Under 5" | D="Zimbabwe" | E="Deaths" | F="Number" | G="Past estimate" | L="GBD"
    H:K  entered values: H=2016, I=2409.307347, J=1498.275304, K=3261.894716
```
