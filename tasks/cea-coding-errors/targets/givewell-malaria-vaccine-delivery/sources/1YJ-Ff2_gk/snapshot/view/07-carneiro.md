# Carneiro

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" [note] | B="https://doi.org/10.1371/journal.pone.0008988" | E="Carneiro results summary"
[2] A="Age in months" | B="Predicted Malaria Mortality" | F="High transmission" | G="Medium transmission"
[3] B="High transmission intensity (EIR >100)" | C="Medium transmission intensity (EIR 10-100)" | E="Time period (months)" | F:G="% of u5 deaths" | K="High" | L="Medium"
[4] J="Share of u5 malaria mortality for children under 6 months"
    A:C,E  entered values: A=1, B=1.9, C=0.11, E=1
    F  =B4/SUM($B$4:$B$63)   <- as written in F4  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.02039283031
    G  =C4/SUM($C$4:$C$63)   <- as written in G4  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.001347378736
    K:L  =SUM(F4:F9)   <- as written in K4  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.2119781045, L=0.07569818716
    D,H:I  EMPTY (no value, no formula)
[5] J="Share of u5 malaria mortality for children aged 6-18 months"
    A:C,E  entered values: A=2, B=2.79, C=0.47, E=2
    F  =B5/SUM($B$4:$B$63)   <- as written in F5  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.02994526135
    G  =C5/SUM($C$4:$C$63)   <- as written in G5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.005756981872
    K:L  =SUM(F10:F21)   <- as written in K5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.415799077, L=0.3231259187
    D,H:I  EMPTY (no value, no formula)
[6] J="Share of u5 malaria mortality for children aged 19-30 months"
    A:C,E  entered values: A=3, B=3.36, C=0.9, E=3
    F  =B6/SUM($B$4:$B$63)   <- as written in F6  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03606311044
    G  =C6/SUM($C$4:$C$63)   <- as written in G6  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.01102400784
    K:L  =SUM(F22:F33)   <- as written in K6  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.2008157132, L=0.2562469378
    D,H:I  EMPTY (no value, no formula)
[7] J="Share of u5 malaria mortality for children aged 31-42 months"
    A:C,E  entered values: A=4, B=3.73, C=1.28, E=4
    F  =B7/SUM($B$4:$B$63)   <- as written in F7  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.04003434582
    G  =C7/SUM($C$4:$C$63)   <- as written in G7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.01567858893
    K:L  =SUM(F34:F45)   <- as written in K7  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.0985295696, L=0.1762616365
    D,H:I  EMPTY (no value, no formula)
[8] J="Share of u5 malaria mortality for children aged 43-54 months"
    A:C,E  entered values: A=5, B=3.94, C=1.59, E=5
    F  =B8/SUM($B$4:$B$63)   <- as written in F8  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.04228829022
    G  =C8/SUM($C$4:$C$63)   <- as written in G8  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.01947574718
    K:L  =SUM(F46:F57)   <- as written in K8  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.05452398841, L=0.1218765311
    D,H:I  EMPTY (no value, no formula)
[9] J="Share of u5 malaria mortality for children aged 55-59 months"
    A:C,E  entered values: A=6, B=4.03, C=1.83, E=6
    F  =B9/SUM($B$4:$B$63)   <- as written in F9  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.04325426639
    G  =C9/SUM($C$4:$C$63)   <- as written in G9  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.02241548261
    K:L  =SUM(F58:F63)   <- as written in K9  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.01835354728, L=0.04679078883
    D,H:I  EMPTY (no value, no formula)
[10]
    A:C,E  entered values: A=7, B=4.03, C=2.01, E=7
    F  =B10/SUM($B$4:$B$63)   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.04325426639
    G  =C10/SUM($C$4:$C$63)   <- as written in G10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02462028417
    D  EMPTY (no value, no formula)
[11] J="Share of u5 malaria mortality for children under 6 months"
    A:C,E  entered values: A=8, B=3.96, C=2.13, E=8
    F  =B11/SUM($B$4:$B$63)   <- as written in F11  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.04250295159
    G  =C11/SUM($C$4:$C$63)   <- as written in G11  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.02609015189
    K:L  =K4   <- as written in K11  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.2119781045, L=0.07569818716
    D,H:I  EMPTY (no value, no formula)
[12] J="Share of u5 malaria mortality for children aged 6-12 months"
    A:C,E  entered values: A=9, B=3.84, C=2.22, E=9
    F  =B12/SUM($B$4:$B$63)   <- as written in F12  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.04121498336
    G  =C12/SUM($C$4:$C$63)   <- as written in G12  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.02719255267
    K:L  =SUM(F10:F15)   <- as written in K12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.2403134056, L=0.1618079373
    D,H:I  EMPTY (no value, no formula)
[13] J="Share of u5 malaria mortality for children aged 12-18 months"
    A:C,E  entered values: A=10, B=3.69, C=2.27, E=10
    F  =B13/SUM($B$4:$B$63)   <- as written in F13  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03960502308
    G  =C13/SUM($C$4:$C$63)   <- as written in G13  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.02780499755
    K:L  =SUM(F16:F21)   <- as written in K13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.1754856714, L=0.1613179814
    D,H:I  EMPTY (no value, no formula)
[14] J="Share of u5 malaria mortality for children aged 19-30 months"
    A:C,E  entered values: A=11, B=3.52, C=2.29, E=11
    F  =B14/SUM($B$4:$B$63)   <- as written in F14  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03778040142
    G  =C14/SUM($C$4:$C$63)   <- as written in G14  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.0280499755
    K:L  =K6   <- as written in K14  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.2008157132, L=0.2562469378
    D,H:I  EMPTY (no value, no formula)
[15] J="Share of u5 malaria mortality for children aged 31-42 months"
    A:C,E  entered values: A=12, B=3.35, C=2.29, E=12
    F  =B15/SUM($B$4:$B$63)   <- as written in F15  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03595577976
    G  =C15/SUM($C$4:$C$63)   <- as written in G15  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.0280499755
    K:L  =K7   <- as written in K15  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.0985295696, L=0.1762616365
    D,H:I  EMPTY (no value, no formula)
[16] J="Share of u5 malaria mortality for children aged 43-54 months"
    A:C,E  entered values: A=13, B=3.16, C=2.28, E=13
    F  =B16/SUM($B$4:$B$63)   <- as written in F16  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03391649673
    G  =C16/SUM($C$4:$C$63)   <- as written in G16  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.02792748653
    K:L  =K8   <- as written in K16  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.05452398841, L=0.1218765311
    D,H:I  EMPTY (no value, no formula)
[17] J="Share of u5 malaria mortality for children aged 55-59 months"
    A:C,E  entered values: A=14, B=2.98, C=2.26, E=14
    F  =B17/SUM($B$4:$B$63)   <- as written in F17  (pattern 1 of 3 in this row)  fmt 0.00%
        values: F=0.03198454438
    G  =C17/SUM($C$4:$C$63)   <- as written in G17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.02768250857
    K:L  =K9   <- as written in K17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: K=0.01835354728, L=0.04679078883
    D,H:I  EMPTY (no value, no formula)
[18]
    A:C,E  entered values: A=15, B=2.8, C=2.22, E=15
    F  =B18/SUM($B$4:$B$63)   <- as written in F18  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.03005259204
    G  =C18/SUM($C$4:$C$63)   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02719255267
    D  EMPTY (no value, no formula)
[19]
    A:C,E  entered values: A=16, B=2.63, C=2.18, E=16
    F  =B19/SUM($B$4:$B$63)   <- as written in F19  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.02822797038
    G  =C19/SUM($C$4:$C$63)   <- as written in G19  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02670259677
    D  EMPTY (no value, no formula)
[20]
    A:C,E  entered values: A=17, B=2.47, C=2.14, E=17
    F  =B20/SUM($B$4:$B$63)   <- as written in F20  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.0265106794
    G  =C20/SUM($C$4:$C$63)   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02621264086
    D  EMPTY (no value, no formula)
[21]
    A:C,E  entered values: A=18, B=2.31, C=2.09, E=18
    F  =B21/SUM($B$4:$B$63)   <- as written in F21  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.02479338843
    G  =C21/SUM($C$4:$C$63)   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02560019598
    D  EMPTY (no value, no formula)
[22]
    A:C,E  entered values: A=19, B=2.17, C=2.04, E=19
    F  =B22/SUM($B$4:$B$63)   <- as written in F22  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.02329075883
    G  =C22/SUM($C$4:$C$63)   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.0249877511
    D  EMPTY (no value, no formula)
[23]
    A:C,E  entered values: A=20, B=2.03, C=1.98, E=20
    F  =B23/SUM($B$4:$B$63)   <- as written in F23  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.02178812923
    G  =C23/SUM($C$4:$C$63)   <- as written in G23  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02425281725
    D  EMPTY (no value, no formula)
[24]
    A:C,E  entered values: A=21, B=1.9, C=1.93, E=21
    F  =B24/SUM($B$4:$B$63)   <- as written in F24  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.02039283031
    G  =C24/SUM($C$4:$C$63)   <- as written in G24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02364037237
    D  EMPTY (no value, no formula)
[25]
    A:C,E  entered values: A=22, B=1.78, C=1.87, E=22
    F  =B25/SUM($B$4:$B$63)   <- as written in F25  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01910486208
    G  =C25/SUM($C$4:$C$63)   <- as written in G25  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02290543851
    D  EMPTY (no value, no formula)
[26]
    A:C,E  entered values: A=23, B=1.67, C=1.82, E=23
    F  =B26/SUM($B$4:$B$63)   <- as written in F26  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01792422454
    G  =C26/SUM($C$4:$C$63)   <- as written in G26  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02229299363
    D  EMPTY (no value, no formula)
[27]
    A:C,E  entered values: A=24, B=1.56, C=1.77, E=24
    F  =B27/SUM($B$4:$B$63)   <- as written in F27  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01674358699
    G  =C27/SUM($C$4:$C$63)   <- as written in G27  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02168054875
    D  EMPTY (no value, no formula)
[28]
    A:C,E  entered values: A=25, B=1.47, C=1.71, E=25
    F  =B28/SUM($B$4:$B$63)   <- as written in F28  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01577761082
    G  =C28/SUM($C$4:$C$63)   <- as written in G28  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02094561489
    D  EMPTY (no value, no formula)
[29]
    A:C,E  entered values: A=26, B=1.38, C=1.66, E=26
    F  =B29/SUM($B$4:$B$63)   <- as written in F29  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01481163465
    G  =C29/SUM($C$4:$C$63)   <- as written in G29  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.02033317001
    D  EMPTY (no value, no formula)
[30]
    A:C,E  entered values: A=27, B=1.3, C=1.61, E=27
    F  =B30/SUM($B$4:$B$63)   <- as written in F30  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01395298916
    G  =C30/SUM($C$4:$C$63)   <- as written in G30  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01972072513
    D  EMPTY (no value, no formula)
[31]
    A:C,E  entered values: A=28, B=1.22, C=1.56, E=28
    F  =B31/SUM($B$4:$B$63)   <- as written in F31  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01309434367
    G  =C31/SUM($C$4:$C$63)   <- as written in G31  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01910828025
    D  EMPTY (no value, no formula)
[32]
    A:C,E  entered values: A=29, B=1.15, C=1.51, E=29
    F  =B32/SUM($B$4:$B$63)   <- as written in F32  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01234302887
    G  =C32/SUM($C$4:$C$63)   <- as written in G32  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01849583537
    D  EMPTY (no value, no formula)
[33]
    A:C,E  entered values: A=30, B=1.08, C=1.46, E=30
    F  =B33/SUM($B$4:$B$63)   <- as written in F33  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01159171407
    G  =C33/SUM($C$4:$C$63)   <- as written in G33  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01788339049
    D  EMPTY (no value, no formula)
[34]
    A:C,E  entered values: A=31, B=1.02, C=1.42, E=31
    F  =B34/SUM($B$4:$B$63)   <- as written in F34  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01094772996
    G  =C34/SUM($C$4:$C$63)   <- as written in G34  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01739343459
    D  EMPTY (no value, no formula)
[35]
    A:C,E  entered values: A=32, B=0.96, C=1.37, E=32
    F  =B35/SUM($B$4:$B$63)   <- as written in F35  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.01030374584
    G  =C35/SUM($C$4:$C$63)   <- as written in G35  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01678098971
    D  EMPTY (no value, no formula)
[36]
    A:C,E  entered values: A=33, B=0.91, C=1.33, E=33
    F  =B36/SUM($B$4:$B$63)   <- as written in F36  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.009767092412
    G  =C36/SUM($C$4:$C$63)   <- as written in G36  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01629103381
    D  EMPTY (no value, no formula)
[37]
    A:C,E  entered values: A=34, B=0.86, C=1.29, E=34
    F  =B37/SUM($B$4:$B$63)   <- as written in F37  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.009230438983
    G  =C37/SUM($C$4:$C$63)   <- as written in G37  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.0158010779
    D  EMPTY (no value, no formula)
[38]
    A:C,E  entered values: A=35, B=0.81, C=1.25, E=35
    F  =B38/SUM($B$4:$B$63)   <- as written in F38  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.008693785553
    G  =C38/SUM($C$4:$C$63)   <- as written in G38  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.015311122
    D  EMPTY (no value, no formula)
[39]
    A:C,E  entered values: A=36, B=0.77, C=1.21, E=36
    F  =B39/SUM($B$4:$B$63)   <- as written in F39  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.00826446281
    G  =C39/SUM($C$4:$C$63)   <- as written in G39  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.0148211661
    D  EMPTY (no value, no formula)
[40]
    A:C,E  entered values: A=37, B=0.73, C=1.17, E=37
    F  =B40/SUM($B$4:$B$63)   <- as written in F40  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.007835140067
    G  =C40/SUM($C$4:$C$63)   <- as written in G40  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01433121019
    D  EMPTY (no value, no formula)
[41]
    A:C,E  entered values: A=38, B=0.69, C=1.14, E=38
    F  =B41/SUM($B$4:$B$63)   <- as written in F41  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.007405817323
    G  =C41/SUM($C$4:$C$63)   <- as written in G41  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01396374326
    D  EMPTY (no value, no formula)
[42]
    A:C,E  entered values: A=39, B=0.66, C=1.1, E=39
    F  =B42/SUM($B$4:$B$63)   <- as written in F42  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.007083825266
    G  =C42/SUM($C$4:$C$63)   <- as written in G42  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01347378736
    D  EMPTY (no value, no formula)
[43]
    A:C,E  entered values: A=40, B=0.62, C=1.07, E=40
    F  =B43/SUM($B$4:$B$63)   <- as written in F43  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.006654502522
    G  =C43/SUM($C$4:$C$63)   <- as written in G43  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01310632043
    D  EMPTY (no value, no formula)
[44]
    A:C,E  entered values: A=41, B=0.59, C=1.04, E=41
    F  =B44/SUM($B$4:$B$63)   <- as written in F44  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.006332510465
    G  =C44/SUM($C$4:$C$63)   <- as written in G44  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.0127388535
    D  EMPTY (no value, no formula)
[45]
    A:C,E  entered values: A=42, B=0.56, C=1, E=42
    F  =B45/SUM($B$4:$B$63)   <- as written in F45  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.006010518407
    G  =C45/SUM($C$4:$C$63)   <- as written in G45  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.0122488976
    D  EMPTY (no value, no formula)
[46]
    A:C,E  entered values: A=43, B=0.54, C=0.97, E=43
    F  =B46/SUM($B$4:$B$63)   <- as written in F46  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.005795857036
    G  =C46/SUM($C$4:$C$63)   <- as written in G46  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01188143067
    D  EMPTY (no value, no formula)
[47]
    A:C,E  entered values: A=44, B=0.51, C=0.94, E=44
    F  =B47/SUM($B$4:$B$63)   <- as written in F47  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.005473864978
    G  =C47/SUM($C$4:$C$63)   <- as written in G47  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01151396374
    D  EMPTY (no value, no formula)
[48]
    A:C,E  entered values: A=45, B=0.49, C=0.92, E=45
    F  =B48/SUM($B$4:$B$63)   <- as written in F48  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.005259203606
    G  =C48/SUM($C$4:$C$63)   <- as written in G48  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01126898579
    D  EMPTY (no value, no formula)
[49]
    A:C,E  entered values: A=46, B=0.47, C=0.89, E=46
    F  =B49/SUM($B$4:$B$63)   <- as written in F49  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.005044542235
    G  =C49/SUM($C$4:$C$63)   <- as written in G49  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01090151886
    D  EMPTY (no value, no formula)
[50]
    A:C,E  entered values: A=47, B=0.44, C=0.86, E=47
    F  =B50/SUM($B$4:$B$63)   <- as written in F50  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.004722550177
    G  =C50/SUM($C$4:$C$63)   <- as written in G50  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01053405194
    D  EMPTY (no value, no formula)
[51]
    A:C,E  entered values: A=48, B=0.43, C=0.84, E=48
    F  =B51/SUM($B$4:$B$63)   <- as written in F51  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.004615219491
    G  =C51/SUM($C$4:$C$63)   <- as written in G51  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.01028907398
    D  EMPTY (no value, no formula)
[52]
    A:C,E  entered values: A=49, B=0.41, C=0.81, E=49
    F  =B52/SUM($B$4:$B$63)   <- as written in F52  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.00440055812
    G  =C52/SUM($C$4:$C$63)   <- as written in G52  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.009921607055
    D  EMPTY (no value, no formula)
[53]
    A:C,E  entered values: A=50, B=0.39, C=0.79, E=50
    F  =B53/SUM($B$4:$B$63)   <- as written in F53  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.004185896748
    G  =C53/SUM($C$4:$C$63)   <- as written in G53  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.009676629103
    D  EMPTY (no value, no formula)
[54]
    A:C,E  entered values: A=51, B=0.37, C=0.77, E=51
    F  =B54/SUM($B$4:$B$63)   <- as written in F54  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.003971235376
    G  =C54/SUM($C$4:$C$63)   <- as written in G54  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.009431651151
    D  EMPTY (no value, no formula)
[55]
    A:C,E  entered values: A=52, B=0.36, C=0.74, E=52
    F  =B55/SUM($B$4:$B$63)   <- as written in F55  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.00386390469
    G  =C55/SUM($C$4:$C$63)   <- as written in G55  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.009064184223
    D  EMPTY (no value, no formula)
[56]
    A:C,E  entered values: A=53, B=0.34, C=0.72, E=53
    F  =B56/SUM($B$4:$B$63)   <- as written in F56  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.003649243319
    G  =C56/SUM($C$4:$C$63)   <- as written in G56  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.008819206271
    D  EMPTY (no value, no formula)
[57]
    A:C,E  entered values: A=54, B=0.33, C=0.7, E=54
    F  =B57/SUM($B$4:$B$63)   <- as written in F57  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.003541912633
    G  =C57/SUM($C$4:$C$63)   <- as written in G57  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.008574228319
    D  EMPTY (no value, no formula)
[58]
    A:C,E  entered values: A=55, B=0.31, C=0.68, E=55
    F  =B58/SUM($B$4:$B$63)   <- as written in F58  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.003327251261
    G  =C58/SUM($C$4:$C$63)   <- as written in G58  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.008329250367
    D  EMPTY (no value, no formula)
[59]
    A:C,E  entered values: A=56, B=0.3, C=0.66, E=56
    F  =B59/SUM($B$4:$B$63)   <- as written in F59  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.003219920575
    G  =C59/SUM($C$4:$C$63)   <- as written in G59  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.008084272415
    D  EMPTY (no value, no formula)
[60]
    A:C,E  entered values: A=57, B=0.29, C=0.65, E=57
    F  =B60/SUM($B$4:$B$63)   <- as written in F60  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.003112589889
    G  =C60/SUM($C$4:$C$63)   <- as written in G60  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.007961783439
    D  EMPTY (no value, no formula)
[61]
    A:C,E  entered values: A=58, B=0.28, C=0.63, E=58
    F  =B61/SUM($B$4:$B$63)   <- as written in F61  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.003005259204
    G  =C61/SUM($C$4:$C$63)   <- as written in G61  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.007716805488
    D  EMPTY (no value, no formula)
[62]
    A:C,E  entered values: A=59, B=0.27, C=0.61, E=59
    F  =B62/SUM($B$4:$B$63)   <- as written in F62  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.002897928518
    G  =C62/SUM($C$4:$C$63)   <- as written in G62  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.007471827536
    D  EMPTY (no value, no formula)
[63]
    A:C,E  entered values: A=60, B=0.26, C=0.59, E=60
    F  =B63/SUM($B$4:$B$63)   <- as written in F63  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.002790597832
    G  =C63/SUM($C$4:$C$63)   <- as written in G63  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.007226849584
    D  EMPTY (no value, no formula)
[64]
    A:C  entered values: A=61, B=0.25, C=0.58
[65]
    A:C  entered values: A=62, B=0.24, C=0.56
[66]
    A:C  entered values: A=63, B=0.23, C=0.55
[67]
    A:C  entered values: A=64, B=0.22, C=0.53
[68]
    A:C  entered values: A=65, B=0.22, C=0.52
[69]
    A:C  entered values: A=66, B=0.21, C=0.51
[70]
    A:C  entered values: A=67, B=0.2, C=0.49
[71]
    A:C  entered values: A=68, B=0.19, C=0.48
[72]
    A:C  entered values: A=69, B=0.19, C=0.47
[73]
    A:C  entered values: A=70, B=0.18, C=0.46
[74]
    A:C  entered values: A=71, B=0.17, C=0.44
[75]
    A:C  entered values: A=72, B=0.17, C=0.43
[76]
    A:C  entered values: A=73, B=0.16, C=0.42
[77]
    A:C  entered values: A=74, B=0.16, C=0.41
[78]
    A:C  entered values: A=75, B=0.15, C=0.4
[79]
    A:C  entered values: A=76, B=0.15, C=0.39
[80]
    A:C  entered values: A=77, B=0.14, C=0.38
[81]
    A:C  entered values: A=78, B=0.14, C=0.37
[82]
    A:C  entered values: A=79, B=0.14, C=0.36
[83]
    A:C  entered values: A=80, B=0.13, C=0.35
[84]
    A:C  entered values: A=81, B=0.13, C=0.35
[85]
    A:C  entered values: A=82, B=0.12, C=0.34
[86]
    A:C  entered values: A=83, B=0.12, C=0.33
[87]
    A:C  entered values: A=84, B=0.12, C=0.32
[88]
    A:C  entered values: A=85, B=0.11, C=0.31
[89]
    A:C  entered values: A=86, B=0.11, C=0.31
[90]
    A:C  entered values: A=87, B=0.11, C=0.3
[91]
    A:C  entered values: A=88, B=0.1, C=0.29
[92]
    A:C  entered values: A=89, B=0.1, C=0.29
[93]
    A:C  entered values: A=90, B=0.1, C=0.28
[94]
    A:C  entered values: A=91, B=0.1, C=0.27
[95]
    A:C  entered values: A=92, B=0.09, C=0.27
[96]
    A:C  entered values: A=93, B=0.09, C=0.26
[97]
    A:C  entered values: A=94, B=0.09, C=0.26
[98]
    A:C  entered values: A=95, B=0.09, C=0.25
[99]
    A:C  entered values: A=96, B=0.08, C=0.24
[100]
    A:C  entered values: A=97, B=0.08, C=0.24
[101]
    A:C  entered values: A=98, B=0.08, C=0.23
[102]
    A:C  entered values: A=99, B=0.08, C=0.23
[103]
    A:C  entered values: A=100, B=0.08, C=0.22
[104]
    A:C  entered values: A=101, B=0.07, C=0.22
[105]
    A:C  entered values: A=102, B=0.07, C=0.21
[106]
    A:C  entered values: A=103, B=0.07, C=0.21
[107]
    A:C  entered values: A=104, B=0.07, C=0.21
[108]
    A:C  entered values: A=105, B=0.07, C=0.2
[109]
    A:C  entered values: A=106, B=0.07, C=0.2
[110]
    A:C  entered values: A=107, B=0.06, C=0.19
[111]
    A:C  entered values: A=108, B=0.06, C=0.19
[112]
    A:C  entered values: A=109, B=0.06, C=0.19
[113]
    A:C  entered values: A=110, B=0.06, C=0.18
[114]
    A:C  entered values: A=111, B=0.06, C=0.18
[115]
    A:C  entered values: A=112, B=0.06, C=0.17
[116]
    A:C  entered values: A=113, B=0.06, C=0.17
[117]
    A:C  entered values: A=114, B=0.06, C=0.17
[118]
    A:C  entered values: A=115, B=0.05, C=0.16
[119]
    A:C  entered values: A=116, B=0.05, C=0.16
[120]
    A:C  entered values: A=117, B=0.05, C=0.16
[121]
    A:C  entered values: A=118, B=0.05, C=0.15
[122]
    A:C  entered values: A=119, B=0.05, C=0.15
[123]
    A:C  entered values: A=120, B=0.05, C=0.15
[124] A="Total %"
    B:C  entered values: B=100, C=100
```
