# Mortality calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
[2] B="Democratic Republic of the Congo" | C="Guinea" | D="Togo" | E="Uganda" | F="Nigeria" | G="Chad" | H="Zambia" | I="South Sudan"
[3] A="Annual post-neonatal (1-11 month) all-cause mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:F,H  =index('GBD 2019 mortality'!$A$1:$J$132,match(concatenate(B$2,2019,"Post Neonatal","All causes","Rate"),'GBD 2019 mortality'!$B$1:$B$132&'GBD 2019 mortality'!$G$1:$G$132&'GBD 2019 mortality'!$D$1:$D$132&'GBD 2019 mortality'!$E$1:$E$132&'GBD 2019 mortality'!$F$1:$F$132,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in B3  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=19.50808715, C=28.6438094, D=17.55863677, E=18.08548184, F=31.67372902, H=16.95148182
    G  =4029.1/100   <- as written in G3  (pattern 2 of 3 in this row)  fmt 0.0
        values: G=40.291
    I  =index('GBD 2019 mortality'!$A$1:$J$196,match(concatenate(I$2,2019,"28-364 days","All causes","Rate"),'GBD 2019 mortality'!$B$1:$B$196&'GBD 2019 mortality'!$G$1:$G$196&'GBD 2019 mortality'!$D$1:$D$196&'GBD 2019 mortality'!$E$1:$E$196&'GBD 2019 mortality'!$F$1:$F$196,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in I3  (pattern 3 of 3 in this row)  fmt 0.0
        values: I=37.37632371
[4] A="Annual 12-59 month all-cause mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:F,H  =index('GBD 2019 mortality'!$A$1:$J$132,match(concatenate(B$2,2019,"1 to 4","All causes","Rate"),'GBD 2019 mortality'!$B$1:$B$132&'GBD 2019 mortality'!$G$1:$G$132&'GBD 2019 mortality'!$D$1:$D$132&'GBD 2019 mortality'!$E$1:$E$132&'GBD 2019 mortality'!$F$1:$F$132,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=4.927386916, C=11.12198875, D=6.083757159, E=4.620765631, F=10.91863558, H=4.135618757
    G  =1263.84/100   <- as written in G4  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: G=12.6384
    I  =index('GBD 2019 mortality'!$A$1:$J$196,match(concatenate(I$2,2019,"1-4 years","All causes","Rate"),'GBD 2019 mortality'!$B$1:$B$196&'GBD 2019 mortality'!$G$1:$G$196&'GBD 2019 mortality'!$D$1:$D$196&'GBD 2019 mortality'!$E$1:$E$196&'GBD 2019 mortality'!$F$1:$F$196,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in I4  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: I=8.019900907
[5] A="Total population, ages 1-11 months"
    B:F,H:I  =index('GBD 2019 population'!$A$1:$M$54,match(CONCATENATE(B2,"Post Neonatal",2019),'GBD 2019 population'!$A$1:$A$54&'GBD 2019 population'!$E$1:$E$54&'GBD 2019 population'!$F$1:$F$54,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B5  fmt #,##0
        values: B=2588275.62, C=418381.755, D=209954.927, E=1389726.82, F=6555737.08, H=542360.8846, I=312473.8751
    G  entered values: G=679765.5845  fmt #,##0
[6] A="Total population, ages 12-59 months"
    B:F,H:I  =index('GBD 2019 population'!$A$1:$M$54,match(CONCATENATE(B2,"1 to 4",2019),'GBD 2019 population'!$A$1:$A$54&'GBD 2019 population'!$E$1:$E$54&'GBD 2019 population'!$F$1:$F$54,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B6  fmt #,##0
        values: B=10821148.6, C=1689051.29, D=887125.433, E=5581405.25, F=26401071.4, H=2230754.047, I=1176806.224
    G  entered values: G=2593740.178  fmt #,##0
[7] A="Total number of deaths among children aged 1-59 months per year" [note]
    B:I  =(B3*B5+B4*B6)/1000   <- as written in B7  fmt #,##0
        values: B=103812.2924, C=30769.6567, D=9083.578006, E=50924.24471, F=495908.3173, G=60169.16103, H=18419.36895, I=21116.99401
[8] A="Annual 1-59 month all-cause mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:I  =B7/(sum(B5:B6)/1000)   <- as written in B8  fmt #,##0.0
        values: B=7.741741232, C=14.60053821, D=8.279774515, E=7.305017922, F=15.04721908, G=18.38064919, H=6.642122453, I=14.17933001
[10] A="GBD 2019 - Calculation for baseline malaria mortality in 1-59 month olds"
[11] A="Annual post-neonatal (1-11 month) malaria mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:F,H  =index('GBD 2019 mortality'!$A$1:$J$132,match(concatenate(B$2,2019,"Post Neonatal","Malaria","Rate"),'GBD 2019 mortality'!$B$1:$B$132&'GBD 2019 mortality'!$G$1:$G$132&'GBD 2019 mortality'!$D$1:$D$132&'GBD 2019 mortality'!$E$1:$E$132&'GBD 2019 mortality'!$F$1:$F$132,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=6.766709689, C=5.970245755, D=2.739085238, E=5.359722374, F=3.487538434, H=1.671709608
    G  =206.32/100   <- as written in G11  (pattern 2 of 3 in this row)  fmt 0.0
        values: G=2.0632
    I  =index('GBD 2019 mortality'!$A$1:$J$196,match(concatenate(I$2,2019,"28-364 days","Malaria","Rate"),'GBD 2019 mortality'!$B$1:$B$196&'GBD 2019 mortality'!$G$1:$G$196&'GBD 2019 mortality'!$D$1:$D$196&'GBD 2019 mortality'!$E$1:$E$196&'GBD 2019 mortality'!$F$1:$F$196,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in I11  (pattern 3 of 3 in this row)  fmt 0.0
        values: I=6.335822854
[12] A="Annual 12-59 month malaria mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:F,H  =index('GBD 2019 mortality'!$A$1:$J$132,match(concatenate(B$2,2019,"1 to 4","Malaria","Rate"),'GBD 2019 mortality'!$B$1:$B$132&'GBD 2019 mortality'!$G$1:$G$132&'GBD 2019 mortality'!$D$1:$D$132&'GBD 2019 mortality'!$E$1:$E$132&'GBD 2019 mortality'!$F$1:$F$132,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=2.16900166, C=3.105104231, D=1.378812522, E=1.601204666, F=2.596435356, H=0.6386122935
    G  =112.4/100   <- as written in G12  (pattern 2 of 3 in this row)  fmt 0.0
        values: G=1.124
    I  =index('GBD 2019 mortality'!$A$1:$J$196,match(concatenate(I$2,2019,"1-4 years","Malaria","Rate"),'GBD 2019 mortality'!$B$1:$B$196&'GBD 2019 mortality'!$G$1:$G$196&'GBD 2019 mortality'!$D$1:$D$196&'GBD 2019 mortality'!$E$1:$E$196&'GBD 2019 mortality'!$F$1:$F$196,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))/100   <- as written in I12  (pattern 3 of 3 in this row)  fmt 0.0
        values: I=1.501960967
[13] A="Total population, ages 1-11 months"
    B:F,H:I  =index('GBD 2019 population'!$A$1:$M$54,match(CONCATENATE(B2,"Post Neonatal",2019),'GBD 2019 population'!$A$1:$A$54&'GBD 2019 population'!$E$1:$E$54&'GBD 2019 population'!$F$1:$F$54,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2588275.62, C=418381.755, D=209954.927, E=1389726.82, F=6555737.08, H=542360.8846, I=312473.8751
    G  =G5   <- as written in G13  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=679765.5845
[14] A="Total population, ages 12-59 months"
    B:F,H:I  =index('GBD 2019 population'!$A$1:$M$54,match(CONCATENATE(B2,"1 to 4",2019),'GBD 2019 population'!$A$1:$A$54&'GBD 2019 population'!$E$1:$E$54&'GBD 2019 population'!$F$1:$F$54,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10821148.6, C=1689051.29, D=887125.433, E=5581405.25, F=26401071.4, H=2230754.047, I=1176806.224
    G  =G6   <- as written in G14  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=2593740.178
[15] A="Total number of deaths among children aged 1-59 months per year" [note]
    B:I  =(B11*B13+B12*B14)/1000   <- as written in B15  fmt #,##0
        values: B=40985.199, C=7742.522203, D=1798.264097, E=16385.52206, F=91412.06026, G=4317.856314, H=2331.25686, I=3747.296133
[16] A="Annual 1-59 month malaria mortality rate in AMF countries (per 1,000 child-years, GBD 2019)"
    B:I  =B15/(sum(B13:B14)/1000)   <- as written in B16  fmt #,##0.0
        values: B=3.056447341, C=3.673911359, D=1.639136168, E=2.350482231, F=2.773692735, G=1.319031224, H=0.8406636283, I=2.516179553
[18] A="GBD 2004 - Calculation for baseline all-cause mortality in 1-59 month olds"
[19] A="Annual post-neonatal (1-11 month) all-cause mortality in AMF countries (number of deaths, GBD data for 2004)"
    B:F,H  =index('GBD 2019 mortality'!$A$1:$J$132,match(concatenate(B$2,2004,"Post Neonatal","All causes","Number"),'GBD 2019 mortality'!$B$1:$B$132&'GBD 2019 mortality'!$G$1:$G$132&'GBD 2019 mortality'!$D$1:$D$132&'GBD 2019 mortality'!$E$1:$E$132&'GBD 2019 mortality'!$F$1:$F$132,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=120118.9681, C=14408.12641, D=6165.307676, E=53991.51329, F=270198.6387, H=19964.17015
    G  entered values: G=26733.32  fmt #,##0
    I  =index('GBD 2019 mortality'!$A$1:$J$196,match(concatenate(I$2,2004,"28-364 days","All causes","Number"),'GBD 2019 mortality'!$B$1:$B$196&'GBD 2019 mortality'!$G$1:$G$196&'GBD 2019 mortality'!$D$1:$D$196&'GBD 2019 mortality'!$E$1:$E$196&'GBD 2019 mortality'!$F$1:$F$196,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))   <- as written in I19  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=16991.37388
[20] A="Annual 12-59 month all-cause mortality in AMF countries (number of deaths, GBD data for 2004)"
    B:F,H  =index('GBD 2019 mortality'!$A$1:$J$132,match(concatenate(B$2,2004,"1 to 4","All causes","Number"),'GBD 2019 mortality'!$B$1:$B$132&'GBD 2019 mortality'!$G$1:$G$132&'GBD 2019 mortality'!$D$1:$D$132&'GBD 2019 mortality'!$E$1:$E$132&'GBD 2019 mortality'!$F$1:$F$132,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=133036.8376, C=25309.59997, D=10042.54672, E=55808.90157, F=473207.389, H=22299.05836
    G  entered values: G=35567.01  fmt #,##0
    I  =index('GBD 2019 mortality'!$A$1:$J$196,match(concatenate(I$2,2004,"1-4 years","All causes","Number"),'GBD 2019 mortality'!$B$1:$B$196&'GBD 2019 mortality'!$G$1:$G$196&'GBD 2019 mortality'!$D$1:$D$196&'GBD 2019 mortality'!$E$1:$E$196&'GBD 2019 mortality'!$F$1:$F$196,0),match("val",'GBD 2019 mortality'!$A$1:$J$1,0))   <- as written in I20  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=15400.3613
[21] A="Total population, ages 1-11 months"
    B:F,H:I  =index('GBD 2019 population'!$A$1:$M$54,match(CONCATENATE(B2,"Post Neonatal",2004),'GBD 2019 population'!$A$1:$A$54&'GBD 2019 population'!$E$1:$E$54&'GBD 2019 population'!$F$1:$F$54,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B21  fmt #,##0
        values: B=2197852.75, C=316008.726, D=189832.305, E=1159444.52, F=5301195.12, H=423281.3366, I=304750.0848
    G  entered values: G=422055.1111  fmt #,##0
[22] A="Total population, ages 12-59 months"
    B:F,H:I  =index('GBD 2019 population'!$A$1:$M$54,match(CONCATENATE(B2,"1 to 4",2004),'GBD 2019 population'!$A$1:$A$54&'GBD 2019 population'!$E$1:$E$54&'GBD 2019 population'!$F$1:$F$54,0),match("val",'GBD 2019 population'!$A$1:$M$1,0))   <- as written in B22  fmt #,##0
        values: B=8229254.84, C=1199497.94, D=723370.479, E=4341730.53, F=19198342.4, H=1625015.396, I=1137413.4
    G  entered values: G=1557241.454  fmt #,##0
[23] A="Total population, aged 1-59 months"
    B:I  =sum(B21:B22)   <- as written in B23  fmt #,##0
        values: B=10427107.59, C=1515506.666, D=913202.784, E=5501175.05, F=24499537.52, G=1979296.565, H=2048296.733, I=1442163.485
[24] A="Annual 1-59 month all-cause mortality rate in AMF countries (per 1,000 child-years, GBD data for 2004)"
    B:I  =(sum(B19:B20)/B23)*1000   <- as written in B24  fmt #,##0.0
        values: B=24.27862218, C=26.20755637, D=17.74836288, E=19.95944755, F=30.34367596, G=31.47599562, H=20.6333525, I=22.46051541
[26] A="Change in mortality between 2004 and 2019"
    B:I  =B8/B24-1   <- as written in B26  fmt 0.0%
        values: B=-0.6811293008, C=-0.4428882264, D=-0.5334908029, E=-0.6340070082, F=-0.5041069151, G=-0.416042326, H=-0.6780880637, I=-0.3686997046
```
