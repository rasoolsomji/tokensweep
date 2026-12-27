# Mortality rate calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
[2] B="Democratic Republic of the Congo" | C="Guinea" | D="Togo" | E="Uganda" | F="Chad" | G="Zambia"
[3] A="Annual post-neonatal (1-11 month) all-cause mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:E,G  =index('GBD 2019 mortality'!$A$1:$J$116,match(concatenate(B$2,2019,"Post Neonatal","All causes","Rate"),'GBD 2019 mortality'!$B$1:$B$116&'GBD 2019 mortality'!$G$1:$G$116&'GBD 2019 mortality'!$D$1:$D$116&'GBD 2019 mortality'!$E$1:$E$116&'GBD 2019 mortality'!$F$1:$F$116,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=19.50808715, C=28.6438094, D=17.55863677, E=18.08548184, G=16.95148182
    F  =4029.1/100   <- as written in F3  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=40.291
[4] A="Annual 12-59 month all-cause mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:E,G  =index('GBD 2019 mortality'!$A$1:$J$116,match(concatenate(B$2,2019,"1 to 4","All causes","Rate"),'GBD 2019 mortality'!$B$1:$B$116&'GBD 2019 mortality'!$G$1:$G$116&'GBD 2019 mortality'!$D$1:$D$116&'GBD 2019 mortality'!$E$1:$E$116&'GBD 2019 mortality'!$F$1:$F$116,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.927386916, C=11.12198875, D=6.083757159, E=4.620765631, G=4.135618757
    F  =1263.84/100   <- as written in F4  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: F=12.6384
[5] A="Total population, ages 1-11 months"
    B:E,G  =index('GBD 2019 population'!$A$1:$M$50,match(CONCATENATE(B2,"Post Neonatal",2019),'GBD 2019 population'!$A$1:$A$50&'GBD 2019 population'!$E$1:$E$50&'GBD 2019 population'!$F$1:$F$50,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B5  fmt #,##0
        values: B=2588275.62, C=418381.755, D=209954.927, E=1389726.82, G=542360.8846
    F  entered values: F=679765.5845  fmt #,##0
[6] A="Total population, ages 12-59 months"
    B:E,G  =index('GBD 2019 population'!$A$1:$M$50,match(CONCATENATE(B2,"1 to 4",2019),'GBD 2019 population'!$A$1:$A$50&'GBD 2019 population'!$E$1:$E$50&'GBD 2019 population'!$F$1:$F$50,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B6  fmt #,##0
        values: B=10821148.6, C=1689051.29, D=887125.433, E=5581405.25, G=2230754.047
    F  entered values: F=2593740.178  fmt #,##0
[7] A="Total number of deaths among children aged 1-59 months per year" [note]
    B:G  =(B3*B5+B4*B6)/1000   <- as written in B7  fmt #,##0
        values: B=103812.2924, C=30769.6567, D=9083.578006, E=50924.24471, F=60169.16103, G=18419.36895
[8] A="Annual 1-59 month all-cause mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:G  =B7/(sum(B5:B6)/1000)   <- as written in B8  fmt #,##0.0
        values: B=7.741741232, C=14.60053821, D=8.279774515, E=7.305017922, F=18.38064919, G=6.642122453
[10] A="GBD 2019 - Calculation for baseline malaria mortality in 1-59 month olds"
[11] A="Annual post-neonatal (1-11 month) malaria mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:E,G  =index('GBD 2019 mortality'!$A$1:$J$116,match(concatenate(B$2,2019,"Post Neonatal","Malaria","Rate"),'GBD 2019 mortality'!$B$1:$B$116&'GBD 2019 mortality'!$G$1:$G$116&'GBD 2019 mortality'!$D$1:$D$116&'GBD 2019 mortality'!$E$1:$E$116&'GBD 2019 mortality'!$F$1:$F$116,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=6.766709689, C=5.970245755, D=2.739085238, E=5.359722374, G=1.671709608
    F  =206.32/100   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=2.0632
[12] A="Annual 12-59 month malaria mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:E,G  =index('GBD 2019 mortality'!$A$1:$J$116,match(concatenate(B$2,2019,"1 to 4","Malaria","Rate"),'GBD 2019 mortality'!$B$1:$B$116&'GBD 2019 mortality'!$G$1:$G$116&'GBD 2019 mortality'!$D$1:$D$116&'GBD 2019 mortality'!$E$1:$E$116&'GBD 2019 mortality'!$F$1:$F$116,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=2.16900166, C=3.105104231, D=1.378812522, E=1.601204666, G=0.6386122935
    F  =112.4/100   <- as written in F12  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=1.124
[13] A="Total population, ages 1-11 months"
    B:E,G  =index('GBD 2019 population'!$A$1:$M$50,match(CONCATENATE(B2,"Post Neonatal",2019),'GBD 2019 population'!$A$1:$A$50&'GBD 2019 population'!$E$1:$E$50&'GBD 2019 population'!$F$1:$F$50,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2588275.62, C=418381.755, D=209954.927, E=1389726.82, G=542360.8846
    F  =F5   <- as written in F13  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=679765.5845
[14] A="Total population, ages 12-59 months"
    B:E,G  =index('GBD 2019 population'!$A$1:$M$50,match(CONCATENATE(B2,"1 to 4",2019),'GBD 2019 population'!$A$1:$A$50&'GBD 2019 population'!$E$1:$E$50&'GBD 2019 population'!$F$1:$F$50,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10821148.6, C=1689051.29, D=887125.433, E=5581405.25, G=2230754.047
    F  =F6   <- as written in F14  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=2593740.178
[15] A="Total number of deaths among children aged 1-59 months per year" [note]
    B:G  =(B11*B13+B12*B14)/1000   <- as written in B15  fmt #,##0
        values: B=40985.199, C=7742.522203, D=1798.264097, E=16385.52206, F=4317.856314, G=2331.25686
[16] A="Annual 1-59 month malaria mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:G  =B15/(sum(B13:B14)/1000)   <- as written in B16  fmt #,##0.0
        values: B=3.056447341, C=3.673911359, D=1.639136168, E=2.350482231, F=1.319031224, G=0.8406636283
[18] A="% in settings today"
    B:G  =B16/B8   <- as written in B18  fmt 0%
        values: B=0.3948010207, C=0.2516284884, D=0.1979686964, E=0.3217626919, F=0.07176194981, G=0.1265655119
[19] A="% in trials"
    B:G  ='Child mortality meta-analysis'!$H$8   <- as written in B19  fmt 0%
        values: B=0.1482055876, C=0.1482055876, D=0.1482055876, E=0.1482055876, F=0.1482055876, G=0.1482055876
[20] A="Ratio"
    B:E  =B18/B19   <- as written in B20  fmt 0%
        values: B=2.663874063, C=1.697834019, D=1.335770801, E=2.171056417
[21] A="Andrew's CEA"
    B:E  entered values: B=3, C=2.1, D=1.5, E=2.6  fmt 0%
[22] A="Current CEA"
    B:E  entered values: B=1.8, C=1.24, D=0.86, E=1.53  fmt 0%
```
