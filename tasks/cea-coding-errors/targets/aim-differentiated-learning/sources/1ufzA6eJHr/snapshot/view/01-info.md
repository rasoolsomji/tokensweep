# Info

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Geographic Weighted Factor Model: NAME OF INTERVENTION/ACTIVITY"
[2] A="Objective"
[3] B="To identify possible appropriate geographies for a new Differential Learning intervention"
[5] A="Indicators used"
[6] B="Name" | C="Definition" | D="Rationale" | E="Weight & Manipulations" | F="Source"
[7] B="[Name of indicator]" | C="[A definition, where possible from the source itself]" | D="[Why are you using this indicator, quality, and limitations - if the indicator is approximating something that would have been better but you dont have, then say so!]" | E="[The weight assigned, if inverted, etc.]" | F="[Source]"
[11] A="Note scores are transformed using z-scores. A Z-score is a numerical measurement, used in statistics, of a value’s relationship to the mean of a group of values, measured in terms of standard deviations from the mean. For some background on their use, see https://www.charityentrepreneurship.com/weighted-factor-model"
[12] A="Results"
[13] C="School popuation (age 5-14, log)" | J="Cost-effectiveness (pessimistic)"
    D:H  ='Geographic Assesment'!H7   <- as written in D13  fmt #,##0
        values: D=Learning deprivation, E=GDP/capita, F=TaRL Africa or Pratham present, G=Elite consult, H=FSI
[14]
    C:H,J  entered values: C=0.2, D=0.3, E=0.15, F=0.15, G=0.1, H=0.1, J=0  fmt 0%
    I  EMPTY (no value, no formula)
[15]
    A  entered values: A=1
    B  ='Geographic Assesment'!A8   <- as written in B15  (pattern 1 of 8 in this row)
        values: B=Philippines
    C  =VLOOKUP(B15,'Data summary'!$A$2:$G$200,2)   <- as written in C15  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=7.392406027
    D  =VLOOKUP(B15,'Data summary'!$A$2:$G$200,3)   <- as written in D15  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=90.4
    E  =VLOOKUP(B15,'Data summary'!$A$2:$G$200,4)   <- as written in E15  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=3499.10728
    F  =VLOOKUP(B15,'Data summary'!$A$2:$G$200,5)   <- as written in F15  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B15,'Data summary'!$A$2:$G$200,6)   <- as written in G15  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=0.933
    H  =VLOOKUP(B15,'Data summary'!$A$2:$G$200,7)   <- as written in H15  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=75.1
    J  =VLOOKUP(B15,'Data summary'!$A$2:$I$200,9)   <- as written in J15  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=43.69
    I  EMPTY (no value, no formula)
[16]
    A  entered values: A=2
    B  ='Geographic Assesment'!A9   <- as written in B16  (pattern 1 of 8 in this row)
        values: B=Cape Verde
    C  =VLOOKUP(B16,'Data summary'!$A$2:$G$200,2)   <- as written in C16  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.27494073
    D  =VLOOKUP(B16,'Data summary'!$A$2:$G$200,3)   <- as written in D16  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=89
    E  =VLOOKUP(B16,'Data summary'!$A$2:$G$200,4)   <- as written in E16  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=3883.91116
    F  =VLOOKUP(B16,'Data summary'!$A$2:$G$200,5)   <- as written in F16  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B16,'Data summary'!$A$2:$G$200,6)   <- as written in G16  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=0.739
    H  =VLOOKUP(B16,'Data summary'!$A$2:$G$200,7)   <- as written in H16  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=57.2
    J  =VLOOKUP(B16,'Data summary'!$A$2:$I$200,9)   <- as written in J16  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=49.5
    I  EMPTY (no value, no formula)
[17]
    A  entered values: A=3
    B  ='Geographic Assesment'!A10   <- as written in B17  (pattern 1 of 8 in this row)
        values: B=Laos
    C  =VLOOKUP(B17,'Data summary'!$A$2:$G$200,2)   <- as written in C17  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.791960831
    D  =VLOOKUP(B17,'Data summary'!$A$2:$G$200,3)   <- as written in D17  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=97.5
    E  =VLOOKUP(B17,'Data summary'!$A$2:$G$200,4)   <- as written in E17  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=2054.43078
    F  =VLOOKUP(B17,'Data summary'!$A$2:$G$200,5)   <- as written in F17  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B17,'Data summary'!$A$2:$G$200,6)   <- as written in G17  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=-0.223
    H  =VLOOKUP(B17,'Data summary'!$A$2:$G$200,7)   <- as written in H17  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=73.8
    J  =VLOOKUP(B17,'Data summary'!$A$2:$I$200,9)   <- as written in J17  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=26.09
    I  EMPTY (no value, no formula)
[18]
    A  entered values: A=4
    B  ='Geographic Assesment'!A11   <- as written in B18  (pattern 1 of 8 in this row)
        values: B=Dominican Republic
    C  =VLOOKUP(B18,'Data summary'!$A$2:$G$200,2)   <- as written in C18  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.301441771
    D  =VLOOKUP(B18,'Data summary'!$A$2:$G$200,3)   <- as written in D18  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=76.3
    E  =VLOOKUP(B18,'Data summary'!$A$2:$G$200,4)   <- as written in E18  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=10111.2457
    F  =VLOOKUP(B18,'Data summary'!$A$2:$G$200,5)   <- as written in F18  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B18,'Data summary'!$A$2:$G$200,6)   <- as written in G18  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=1.046
    H  =VLOOKUP(B18,'Data summary'!$A$2:$G$200,7)   <- as written in H18  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=60.2
    J  =VLOOKUP(B18,'Data summary'!$A$2:$I$200,9)   <- as written in J18  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=126.41
    I  EMPTY (no value, no formula)
[19]
    A  entered values: A=5
    B  ='Geographic Assesment'!A12   <- as written in B19  (pattern 1 of 8 in this row)
        values: B=Ethiopia
    C  =VLOOKUP(B19,'Data summary'!$A$2:$G$200,2)   <- as written in C19  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=7.336200437
    D  =VLOOKUP(B19,'Data summary'!$A$2:$G$200,3)   <- as written in D19  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=88.7
    E  =VLOOKUP(B19,'Data summary'!$A$2:$G$200,4)   <- as written in E19  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=1027.49863
    F  =VLOOKUP(B19,'Data summary'!$A$2:$G$200,5)   <- as written in F19  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0.5
    G  =VLOOKUP(B19,'Data summary'!$A$2:$G$200,6)   <- as written in G19  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=0.647
    H  =VLOOKUP(B19,'Data summary'!$A$2:$G$200,7)   <- as written in H19  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=98.1
    J  =VLOOKUP(B19,'Data summary'!$A$2:$I$200,9)   <- as written in J19  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=13.15
    I  EMPTY (no value, no formula)
[20]
    A  entered values: A=6
    B  ='Geographic Assesment'!A13   <- as written in B20  (pattern 1 of 8 in this row)
        values: B=DR Congo
    C  =VLOOKUP(B20,'Data summary'!$A$2:$G$200,2)   <- as written in C20  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.27494073
    D  =VLOOKUP(B20,'Data summary'!$A$2:$G$200,3)   <- as written in D20  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=90.8
    E  =VLOOKUP(B20,'Data summary'!$A$2:$G$200,4)   <- as written in E20  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=664.593543
    F  =VLOOKUP(B20,'Data summary'!$A$2:$G$200,5)   <- as written in F20  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B20,'Data summary'!$A$2:$G$200,6)   <- as written in G20  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=0.921
    H  =VLOOKUP(B20,'Data summary'!$A$2:$G$200,7)   <- as written in H20  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=106.7
    J  =VLOOKUP(B20,'Data summary'!$A$2:$I$200,9)   <- as written in J20  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=9.71
    I  EMPTY (no value, no formula)
[21]
    A  entered values: A=7
    B  ='Geographic Assesment'!A16   <- as written in B21  (pattern 1 of 8 in this row)
        values: B=Pakistan
    C  =VLOOKUP(B21,'Data summary'!$A$2:$G$200,2)   <- as written in C21  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=7.627557523
    D  =VLOOKUP(B21,'Data summary'!$A$2:$G$200,3)   <- as written in D21  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=75
    E  =VLOOKUP(B21,'Data summary'!$A$2:$G$200,4)   <- as written in E21  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=1589.26398
    F  =VLOOKUP(B21,'Data summary'!$A$2:$G$200,5)   <- as written in F21  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B21,'Data summary'!$A$2:$G$200,6)   <- as written in G21  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=0.217
    H  =VLOOKUP(B21,'Data summary'!$A$2:$G$200,7)   <- as written in H21  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=91.7
    J  =VLOOKUP(B21,'Data summary'!$A$2:$I$200,9)   <- as written in J21  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=20.05
    I  EMPTY (no value, no formula)
[22]
    A  entered values: A=8
    B  ='Geographic Assesment'!A17   <- as written in B22  (pattern 1 of 8 in this row)
        values: B=Guatemala
    C  =VLOOKUP(B22,'Data summary'!$A$2:$G$200,2)   <- as written in C22  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.54486709
    D  =VLOOKUP(B22,'Data summary'!$A$2:$G$200,3)   <- as written in D22  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=75.9
    E  =VLOOKUP(B22,'Data summary'!$A$2:$G$200,4)   <- as written in E22  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=5473.20856
    F  =VLOOKUP(B22,'Data summary'!$A$2:$G$200,5)   <- as written in F22  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B22,'Data summary'!$A$2:$G$200,6)   <- as written in G22  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=-0.062
    H  =VLOOKUP(B22,'Data summary'!$A$2:$G$200,7)   <- as written in H22  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=74.9
    J  =VLOOKUP(B22,'Data summary'!$A$2:$I$200,9)   <- as written in J22  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=68.62
    I  EMPTY (no value, no formula)
[23]
    A  entered values: A=9
    B  ='Geographic Assesment'!A18   <- as written in B23  (pattern 1 of 8 in this row)
        values: B=Gambia
    C  =VLOOKUP(B23,'Data summary'!$A$2:$G$200,2)   <- as written in C23  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.27494073
    D  =VLOOKUP(B23,'Data summary'!$A$2:$G$200,3)   <- as written in D23  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=76.244
    E  =VLOOKUP(B23,'Data summary'!$A$2:$G$200,4)   <- as written in E23  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=803.808655
    F  =VLOOKUP(B23,'Data summary'!$A$2:$G$200,5)   <- as written in F23  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B23,'Data summary'!$A$2:$G$200,6)   <- as written in G23  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=0.827
    H  =VLOOKUP(B23,'Data summary'!$A$2:$G$200,7)   <- as written in H23  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=76.1
    J  =VLOOKUP(B23,'Data summary'!$A$2:$I$200,9)   <- as written in J23  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=11.43
    I  EMPTY (no value, no formula)
[24]
    A  entered values: A=10
    B  ='Geographic Assesment'!A19   <- as written in B24  (pattern 1 of 8 in this row)
        values: B=Ghana
    C  =VLOOKUP(B24,'Data summary'!$A$2:$G$200,2)   <- as written in C24  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.887871456
    D  =VLOOKUP(B24,'Data summary'!$A$2:$G$200,3)   <- as written in D24  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=76.244
    E  =VLOOKUP(B24,'Data summary'!$A$2:$G$200,4)   <- as written in E24  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=2218.41476
    F  =VLOOKUP(B24,'Data summary'!$A$2:$G$200,5)   <- as written in F24  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0.5
    G  =VLOOKUP(B24,'Data summary'!$A$2:$G$200,6)   <- as written in G24  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=2.336
    H  =VLOOKUP(B24,'Data summary'!$A$2:$G$200,7)   <- as written in H24  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=60.8
    J  =VLOOKUP(B24,'Data summary'!$A$2:$I$200,9)   <- as written in J24  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=28.05
    I  EMPTY (no value, no formula)
[25]
    A  entered values: A=11
    B  ='Geographic Assesment'!A20   <- as written in B25  (pattern 1 of 8 in this row)
        values: B=Myanmar
    C  =VLOOKUP(B25,'Data summary'!$A$2:$G$200,2)   <- as written in C25  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.920619156
    D  =VLOOKUP(B25,'Data summary'!$A$2:$G$200,3)   <- as written in D25  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=89.3
    E  =VLOOKUP(B25,'Data summary'!$A$2:$G$200,4)   <- as written in E25  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=1149.01896
    F  =VLOOKUP(B25,'Data summary'!$A$2:$G$200,5)   <- as written in F25  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B25,'Data summary'!$A$2:$G$200,6)   <- as written in G25  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=-1.09
    H  =VLOOKUP(B25,'Data summary'!$A$2:$G$200,7)   <- as written in H25  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=100
    J  =VLOOKUP(B25,'Data summary'!$A$2:$I$200,9)   <- as written in J25  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=14.81
    I  EMPTY (no value, no formula)
[26]
    A  entered values: A=12
    B  ='Geographic Assesment'!A21   <- as written in B26  (pattern 1 of 8 in this row)
        values: B=Nicaragua
    C  =VLOOKUP(B26,'Data summary'!$A$2:$G$200,2)   <- as written in C26  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.126319961
    D  =VLOOKUP(B26,'Data summary'!$A$2:$G$200,3)   <- as written in D26  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=78.1
    E  =VLOOKUP(B26,'Data summary'!$A$2:$G$200,4)   <- as written in E26  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=2252.31021
    F  =VLOOKUP(B26,'Data summary'!$A$2:$G$200,5)   <- as written in F26  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B26,'Data summary'!$A$2:$G$200,6)   <- as written in G26  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=-1.766
    H  =VLOOKUP(B26,'Data summary'!$A$2:$G$200,7)   <- as written in H26  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=76.7
    J  =VLOOKUP(B26,'Data summary'!$A$2:$I$200,9)   <- as written in J26  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=29.79
    I  EMPTY (no value, no formula)
[27]
    A  entered values: A=13
    B  ='Geographic Assesment'!A23   <- as written in B27  (pattern 1 of 8 in this row)
        values: B=Brazil
    C  =VLOOKUP(B27,'Data summary'!$A$2:$G$200,2)   <- as written in C27  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=7.472623975
    D  =VLOOKUP(B27,'Data summary'!$A$2:$G$200,3)   <- as written in D27  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=45.6
    E  =VLOOKUP(B27,'Data summary'!$A$2:$G$200,4)   <- as written in E27  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=9065.49733
    F  =VLOOKUP(B27,'Data summary'!$A$2:$G$200,5)   <- as written in F27  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B27,'Data summary'!$A$2:$G$200,6)   <- as written in G27  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=2.84
    H  =VLOOKUP(B27,'Data summary'!$A$2:$G$200,7)   <- as written in H27  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=70.3
    J  =VLOOKUP(B27,'Data summary'!$A$2:$I$200,9)   <- as written in J27  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=112.49
    I  EMPTY (no value, no formula)
[28]
    A  entered values: A=14
    B  ='Geographic Assesment'!A24   <- as written in B28  (pattern 1 of 8 in this row)
        values: B=Tanzania
    C  =VLOOKUP(B28,'Data summary'!$A$2:$G$200,2)   <- as written in C28  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=7.227220071
    D  =VLOOKUP(B28,'Data summary'!$A$2:$G$200,3)   <- as written in D28  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=76.244
    E  =VLOOKUP(B28,'Data summary'!$A$2:$G$200,4)   <- as written in E28  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=1193.35962
    F  =VLOOKUP(B28,'Data summary'!$A$2:$G$200,5)   <- as written in F28  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0.5
    G  =VLOOKUP(B28,'Data summary'!$A$2:$G$200,6)   <- as written in G28  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=1.113
    H  =VLOOKUP(B28,'Data summary'!$A$2:$G$200,7)   <- as written in H28  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=75.7
    J  =VLOOKUP(B28,'Data summary'!$A$2:$I$200,9)   <- as written in J28  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=15.23
    I  EMPTY (no value, no formula)
[29]
    A  entered values: A=15
    B  ='Geographic Assesment'!A25   <- as written in B29  (pattern 1 of 8 in this row)
        values: B=Honduras
    C  =VLOOKUP(B29,'Data summary'!$A$2:$G$200,2)   <- as written in C29  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=6.280115044
    D  =VLOOKUP(B29,'Data summary'!$A$2:$G$200,3)   <- as written in D29  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: D=74.3
    E  =VLOOKUP(B29,'Data summary'!$A$2:$G$200,4)   <- as written in E29  (pattern 4 of 8 in this row)  fmt #,##0
        values: E=3012.21734
    F  =VLOOKUP(B29,'Data summary'!$A$2:$G$200,5)   <- as written in F29  (pattern 5 of 8 in this row)  fmt #,##0.00
        values: F=0
    G  =VLOOKUP(B29,'Data summary'!$A$2:$G$200,6)   <- as written in G29  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: G=0.979
    H  =VLOOKUP(B29,'Data summary'!$A$2:$G$200,7)   <- as written in H29  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: H=78.1
    J  =VLOOKUP(B29,'Data summary'!$A$2:$I$200,9)   <- as written in J29  (pattern 8 of 8 in this row)  fmt [$$]#,##0.00
        values: J=38.71
    I  EMPTY (no value, no formula)
[31] A="Navigating the Geographic Assessment"
[33] P="⬅️ The weight given to each indicator"
    H:O  entered values: H=0.05, I=0.45, J=0.2, K=0.1, L=0.05, M=0.05, N=0.05, O=0.05  fmt 0%
[34] P="⬅️ If scores are capped for a specific indicator, the cap number at which they are capped is inputed here."
[35] P="⬅️ Sometimes an indicator will need to be inverted, for instance if high numbers would make it less attractive as a target"
    H:O  entered values: H=1, I=1, J=1, K=-1, L=-1, M=-1, N=1, O=1  fmt #,##0
[36] H="Scale" | K="Neglectedness" | M="Tractability"
[37] C="Sometimes we add some other information for context, for instance the country region ⬇️" | D="If we are using binary criteria, we may include them here, and use Google Sheets' filter function to limit the country selection to a specific set of countries ⬇️"
[38] B="Country" | C="Region" | D="Unlikely to be neglected" | E="Very unsafe countries" | F="High Income Country" | H="DALY burden Hypertesive Heart disease (per 100,000)" | I="DALY Burden - CVD" | J="Sodium Consumption (Mg/day)" | K="Number of relevant policies present (Max 4)" | L="National policy commitment" | M="FSI - Security" | N="Elite Consultation" | O="Policy Enforcement" | P="↙️These are the indicators. They are drawn from the "Data Summary" tab and transformed into Z-scores, accounting for the inputs (Weights, Cap, Inverted)"
[39] B="Indonesia" | C="Southeast Asia" | P="⬅️These are the point estimates for each country"
    D:F,H:O  entered values: D=FALSE, E=FALSE, F=FALSE, H=0.36707229, I=1.748942548, J=1.086726909, K=-0.1765163718, L=-0.5083319707, M=-0.09091305398, N=-0.5032964464, O=0.2678273534  fmt #,##0.000
[40] B="Romania" | C="Europe"
    D:F,H:O  entered values: D=FALSE, E=FALSE, F=TRUE, H=2.43826483, I=0.05555481402, J=2.29632122, K=-0.1765163718, L=1.957078087, M=0.5918857951, N=1.256927287, O=0.3443419415  fmt #,##0.000
[41] B="Japan" | C="East Asia"
    D:F,H:O  entered values: D=FALSE, E=FALSE, F=TRUE, H=-0.2903600221, I=0.4267146386, J=0.9361765445, K=0.7968453354, L=-0.5083319707, M=1.758851101, N=0.8631733468, O=2.027662879  fmt #,##0.000
[42] B="Slovakia" | C="Europe"
    D:F,H:O  entered values: D=FALSE, E=FALSE, F=TRUE, H=1.053927273, I=-0.1846543287, J=2.248300845, K=-0.1765163718, L=1.957078087, M=1.076052252, N=-0.2738061175, O=0.6504002938  fmt #,##0.000
[43] B="Montenegro" | C="Europe"
    D:F,H:O  entered values: D=FALSE, E=FALSE, F=FALSE, H=1.954597181, I=-0.2318185803, J=2.250896541, K=-0.1765163718, L=-0.5083319707, M=-0.4881778389, N=2.239516908, O=0.9339268598  fmt #,##0.000
[46] B="⬇️Other tabs are less important. The Data Summary tab draws the raw data from different indicators, which is then converted into Z-scores and inputted into the final score in the Geographic Assessment tab. The rest of the tabs are usually raw data to be drawn into the Data Summary tab. ⬇️"
```
