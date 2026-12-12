# Past spending by category, Jan-

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria Consortium spending of GiveWell-directed funds on SMC in the period January to December 2020"
[3] A="Category" | B="Expenditure (USD)"
[4] B="Burkina Faso" | C="Chad" | D="Mozambique" | E="Nigeria" | F="Togo" | G="Above-country" | H="Total" | I="Percentage of total spending"
[5] A="SPAQ"
    B:E  ='Source Past spending by categor'!B13   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1945160, C=1371720, D=93660, E=5064390
    H  =sum(B5:G5)   <- as written in H5  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=8474930
    I  =H5/H21   <- as written in I5  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.2701343297
    F:G  EMPTY (no value, no formula)
[6] A="Freight"
    B:E  ='Source Past spending by categor'!B14   <- as written in B6  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=246710, C=137636, D=15659, E=406550
    H  =sum(B6:G6)   <- as written in H6  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=806555
    I  =H6/H21   <- as written in I6  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.02570855386
    F:G  EMPTY (no value, no formula)
[7] A="Other commodities and management"
    B:G  ='Source Past spending by categor'!B15+'Source Past spending by categor'!B16   <- as written in B7  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=748986, C=383493, D=55468, E=899553, F=13459, G=7020
    H  =sum(B7:G7)   <- as written in H7  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=2107979
    I  =H7/H21   <- as written in I7  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.06719081978
[8] A="Total commodities costs"
    B:G  =sum(B5:B7)   <- as written in B8  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2940856, C=1892849, D=164787, E=6370493, F=13459, G=7020
    H  =sum(B8:G8)   <- as written in H8  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=11389464
    I  =H8/H21   <- as written in I8  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.3630337034
[9] A="Planning"
    B:E  ='Source Past spending by categor'!B20+'Source Past spending by categor'!B21   <- as written in B9  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=39701, C=2235, D=31845, E=99169
    H  =sum(B9:G9)   <- as written in H9  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=172950
    I  =H9/H21   <- as written in I9  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.005512698315
    F:G  EMPTY (no value, no formula)
[10] A="Training"
    B:E  ='Source Past spending by categor'!B23+'Source Past spending by categor'!B24   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=430330, C=82158, D=37101, E=965156
    H  =sum(B10:G10)   <- as written in H10  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=1514745
    I  =H10/H21   <- as written in I10  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.04828177051
    F:G  EMPTY (no value, no formula)
[11] A="SPAQ administration"
    B:F  ='Source Past spending by categor'!B25   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1576204, C=1632017, D=25734, E=2598786, F=47074
    H  =sum(B11:G11)   <- as written in H11  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=5879815
    I  =H11/H21   <- as written in I11  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.1874162836
    G  EMPTY (no value, no formula)
[12] A="Monitoring and evaluation"
    B:G  ='Source Past spending by categor'!B26+'Source Past spending by categor'!B27   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=822491, C=583095, D=4027, E=1623932, F=12853, G=59690
    H  =sum(B12:G12)   <- as written in H12  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=3106088
    I  =H12/H21   <- as written in I12  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.09900506553
[13] A="Community engagement"
    B:E  ='Source Past spending by categor'!B22   <- as written in B13  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=226345, C=81846, D=759, E=494153
    H  =sum(B13:G13)   <- as written in H13  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=803103
    I  =H13/H21   <- as written in I13  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.02559852301
    F:G  EMPTY (no value, no formula)
[14] A="Total SMC implementation costs"
    B:G  =SUM(B9:B13)   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3095071, C=2381351, D=99466, E=5781196, F=59927, G=59690
    H  =sum(B14:G14)   <- as written in H14  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=11476701
    I  =H14/H21   <- as written in I14  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.3658143409
[15] A="Staff"
    B:G  ='Source Past spending by categor'!B9   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=403735, C=552854, D=63136, E=2271546, F=25762, G=514690
    H  =sum(B15:G15)   <- as written in H15  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=3831723
    I  =H15/H21   <- as written in I15  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.1221343332
[16] A="Travel"
    B,F:G  ='Source Past spending by categor'!B31   <- as written in B16  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-124, F=4884, G=27295
    H  =sum(B16:G16)   <- as written in H16  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=32055
    I  =H16/H21   <- as written in I16  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.001021737754
    C:E  EMPTY (no value, no formula)
[17] A="Equipment"
    B:E  ='Source Past spending by categor'!B32   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=20562, C=123796, D=72604, E=153646
    H  =sum(B17:G17)   <- as written in H17  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=370608
    I  =H17/H21   <- as written in I17  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.01181295228
    F:G  EMPTY (no value, no formula)
[18] A="Research"
    B:E,G  ='Source Past spending by categor'!B46   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=83531, C=130775, D=47125, E=86023, G=175555
    H  =sum(B18:G18)   <- as written in H18  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=523009
    I  =H18/H21   <- as written in I18  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.01667066108
    F  EMPTY (no value, no formula)
[19] A="Communications and advocacy"
    B:E,G  ='Source Past spending by categor'!B51   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2803, C=3085, D=3581, E=4408, G=37567
    H  =sum(B19:G19)   <- as written in H19  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=51444
    I  =H19/H21   <- as written in I19  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.001639752831
    F  EMPTY (no value, no formula)
[20] A="Overheads"
    B:G  ='Source Past spending by categor'!B33+'Source Past spending by categor'!B54   <- as written in B20  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=815902, C=739107, D=92376, E=1862974, F=20402, G=167256
    H  =sum(B20:G20)   <- as written in H20  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=3698017
    I  =H20/H21   <- as written in I20  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.1178725186
[21] A="Grand total"
    B:I  =B8+SUM(B14:B20)   <- as written in B21  fmt #,##0
        values: B=7362336, C=5823817, D=543075, E=16530286, F=124434, G=989073, H=31373021, I=1
[22] A="Percentage of total spending"
    B  =B21/H21   <- as written in B22  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2346709295
    C:D,F  =C21/$H$21   <- as written in C22  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1856313742, D=0.0173102552, F=0.00396627408
    E  =E21/H21   <- as written in E22  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.5268949394
    G  =G21/H21   <- as written in G22  (pattern 4 of 5 in this row)  fmt 0%
        values: G=0.03152622758
    H  =sum(B22:G22)   <- as written in H22  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1
[23] A="Grand total, with above-country spending allocated proportionally"
    B:F  =B21+(B21/sum($B$21:$F$21)*$G$21)   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7601998.329, C=6013396.713, D=560753.4406, E=17068387.88, F=128484.6359
    H  =sum(B23:G23)   <- as written in H23  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=31373021
    G  EMPTY (no value, no formula)
[24] A="Percentage of total spending, with above-country spending allocated proportionally"
    B:F  =B22/sum($B22:$F22)   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2423100513, C=0.1916741366, D=0.01787374702, E=0.5440466789, F=0.004095386156
    H  =sum(B24:G24)   <- as written in H24  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
    G  EMPTY (no value, no formula)
[26] A="Difference in sums"
    B:H  =abs(B21-'Source Past spending by categor'!B55)   <- as written in B26  fmt "$"#,##0
        values: B=1, C=1, D=0, E=2, F=1, G=1, H=5
```
