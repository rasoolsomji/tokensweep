# Calc Kiln numbers, proportion, 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A:B="[Country name]" | C="zz kilns" [note] | D="# kilns (ZZ + FCBTK)" [note] | E="area" | F="total kiln density" | G="total kilns (country)" | H="total kilns: all types (including clamp)" [note] | I="% of country's kilns that are FCBTK or ZZ in this region" [note]
[2] A:B="IND-Uttar Pradesh"
    C  entered values: C=4174
    D,H  entered values: D=7510, H=143704  fmt #,##0
    E  =VLOOKUP(B2, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E2  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=240928
    F  =D2/E2   <- as written in F2  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.03117113827
    G  =SUM($D$2:$D$10)   <- as written in G2  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    I  =D2/H2   <- as written in I2  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.05226020153
[3] A:B="IND-Bihar"
    C  entered values: C=3455
    D,H  entered values: D=4138, H=143704  fmt #,##0
    E  =VLOOKUP(B3, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E3  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=94163
    F  =D3/E3   <- as written in F3  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.04394507397
    G  =SUM($D$2:$D$10)   <- as written in G3  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    I  =D3/H3   <- as written in I3  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.02879530145
[4] A:B="IND-Haryana"
    C  entered values: C=2214
    D,H  entered values: D=2351, H=143704  fmt #,##0
    E  =VLOOKUP(B4, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E4  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=44212
    F  =D4/E4   <- as written in F4  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.05317560843
    G  =SUM($D$2:$D$10)   <- as written in G4  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    I  =D4/H4   <- as written in I4  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.01636001781
[5] A:B="IND-Punjab"
    C  entered values: C=2045
    D,H  entered values: D=2327, H=143704  fmt #,##0
    E  =VLOOKUP(B5, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E5  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=50362
    F  =D5/E5   <- as written in F5  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.04620547238
    G  =SUM($D$2:$D$10)   <- as written in G5  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    I  =D5/H5   <- as written in I5  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.01619300785
[6] A:B="IND-West Bengal"
    C  entered values: C=1626
    D,H  entered values: D=2291, H=143704  fmt #,##0
    E  =VLOOKUP(B6, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E6  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=88752
    F  =D6/E6   <- as written in F6  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.02581350279
    G  =SUM($D$2:$D$10)   <- as written in G6  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    I  =D6/H6   <- as written in I6  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.0159424929
[7] A:B="IND-Jharkhand"
    C:D  entered values: C=57, D=366
    E  =VLOOKUP(B7, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E7  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=79716
    F  =D7/E7   <- as written in F7  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.004591299112
    G  =SUM($D$2:$D$10)   <- as written in G7  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    H  entered values: H=143704  fmt #,##0
    I  =D7/H7   <- as written in I7  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.002546901965
[8] A:B="IND-Uttarakhand"
    C:D  entered values: C=164, D=233
    E  =VLOOKUP(B8, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E8  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=53483
    F  =D8/E8   <- as written in F8  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.004356524503
    G  =SUM($D$2:$D$10)   <- as written in G8  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    H  entered values: H=143704  fmt #,##0
    I  =D8/H8   <- as written in I8  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.00162138841
[9] A:B="IND-Madhya Pradesh"
    C:D  entered values: C=73, D=212
    E  =VLOOKUP(B9, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E9  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=308252
    F  =D9/E9   <- as written in F9  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.0006877489846
    G  =SUM($D$2:$D$10)   <- as written in G9  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    H  entered values: H=143704  fmt #,##0
    I  =D9/H9   <- as written in I9  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.00147525469
[10] A:B="IND-Himachal Pradesh"
    C:D  entered values: C=133, D=151
    E  =VLOOKUP(B10, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E10  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=55673
    F  =D10/E10   <- as written in F10  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.002712266269
    G  =SUM($D$2:$D$10)   <- as written in G10  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    H  entered values: H=143704  fmt #,##0
    I  =D10/H10   <- as written in I10  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.001050771029
[11] A:B="PAK-Azad Kashmir"
    C:D  entered values: C=1, D=59
    E  =VLOOKUP(B11, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E11  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=13297
    F  =D11/E11   <- as written in F11  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.004437091073
    G  =SUM($D$11:$D$16)   <- as written in G11  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=11277
    H  entered values: H=18000  fmt #,##0
    I  =D11/H11   <- as written in I11  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.003277777778
[12] A:B="PAK-Balochistan"
    C:D  entered values: C=0, D=10
    E  =VLOOKUP(B12, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E12  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=347190
    F  =D12/E12   <- as written in F12  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=2.880267289e-05
    G  =SUM($D$11:$D$16)   <- as written in G12  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=11277
    H  entered values: H=18000  fmt #,##0
    I  =D12/H12   <- as written in I12  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.0005555555556
[13] A:B="PAK-Islamabad"
    C:D  entered values: C=1, D=28
    E  =VLOOKUP(B13, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E13  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=906.5
    F  =D13/E13   <- as written in F13  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.03088803089
    G  =SUM($D$11:$D$16)   <- as written in G13  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=11277
    H  entered values: H=18000  fmt #,##0
    I  =D13/H13   <- as written in I13  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.001555555556
[14] A:B="PAK-Khyber-Pakhtunkhwa"
    C:D  entered values: C=8, D=850
    E  =VLOOKUP(B14, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E14  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=101741
    F  =D14/E14   <- as written in F14  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.008354547331
    G  =SUM($D$11:$D$16)   <- as written in G14  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=11277
    H  entered values: H=18000  fmt #,##0
    I  =D14/H14   <- as written in I14  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.04722222222
[15] A:B="PAK-Punjab"
    C  entered values: C=1299
    D,H  entered values: D=9491, H=18000  fmt #,##0
    E  =VLOOKUP(B15, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E15  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=205344
    F  =D15/E15   <- as written in F15  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.04622000156
    G  =SUM($D$11:$D$16)   <- as written in G15  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=11277
    I  =D15/H15   <- as written in I15  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.5272777778
[16] A:B="PAK-Sindh"
    C:D  entered values: C=4, D=839
    E  =VLOOKUP(B16, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E16  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=140914
    F  =D16/E16   <- as written in F16  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.005953986119
    G  =SUM($D$11:$D$16)   <- as written in G16  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=11277
    H  entered values: H=18000  fmt #,##0
    I  =D16/H16   <- as written in I16  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.04661111111
[17] A:B="Nepal"
    C  entered values: C=263
    D,H  entered values: D=1236, H=1800  fmt #,##0
    E  =VLOOKUP(B17, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E17  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=147516
    F  =D17/E17   <- as written in F17  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.008378752135
    G  =D17   <- as written in G17  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=1236
    I  =D17/H17   <- as written in I17  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.6866666667
[18] A:B="Bangladesh"
    C  entered values: C=5011
    D,H  entered values: D=6978, H=6978  fmt #,##0
    E  =VLOOKUP(B18, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E18  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=148460
    F  =D18/E18   <- as written in F18  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.04700255961
    G  =D18   <- as written in G18  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=6978
    I  =D18/H18   <- as written in I18  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=1
[19] A:B="India"
    C  entered values: C=13941
    D,H  entered values: D=19579, H=143704  fmt #,##0
    E  =VLOOKUP(B19, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E19  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=3287263
    F  =D19/E19   <- as written in F19  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.00595601873
    G  =D19   <- as written in G19  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=19579
    I  =D19/H19   <- as written in I19  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.1362453376
[20] A:B="Pakistan"
    C,H  entered values: C=1313, H=18000
    D  entered values: D=11277  fmt #,##0
    E  =VLOOKUP(B20, 'Data Population and land area d'!$B$2:$D$50, 3, FALSE)   <- as written in E20  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=881913
    F  =D20/E20   <- as written in F20  (pattern 2 of 4 in this row)  fmt 0.0000
        values: F=0.01278697559
    G  =D20   <- as written in G20  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=11277
    I  =D20/H20   <- as written in I20  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.6265
[24] I="Hiding for now, but keeping in case it's useful down the line for future modelers"
```
