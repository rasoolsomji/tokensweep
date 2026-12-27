# 3. Substitution Analysis - All 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="ALL WOREDAS - EXCEPT BANJA"
[3] B="Trees Species Planted" | C="% OAF Planted" | D="% Controls Planted" | E="Difference between OAF and Control in % Planting Species" | F="P>|t| OAF Vs Controls for % Planting Species" | G="OAF Number Planted" | H="Control Number Trees Planted" | I="Difference between OAF and Control in Trees Planted" | J="P>|t| OAF Vs Controls for Trees Planted"
[4] B="Total Trees"
    G:H  ='Stata Outputs - All Tree'!C67   <- as written in G4  (pattern 1 of 3 in this row)  fmt 0.00
        values: G=206.0149, H=154.63643
    I  =G4-H4   <- as written in I4  (pattern 2 of 3 in this row)  fmt 0.0
        values: I=51.37847
    J  ='Stata Outputs - All Tree'!E67   <- as written in J4  (pattern 3 of 3 in this row)  fmt 0.000
        values: J=0.18386
[5] B="Decurrens" | L="For this analysis, we look at farmer's self reported data on all tree species they planted in the season to understand tree planting behaviour outside of the OAF provided species. As expected, we see there is a significant impact for all OAF tree species provided both in the percent of households who planted the species and the number of seedlins they planted. There is no substitution effect detec…"
    C:D  ='Stata Outputs - All Tree'!I68   <- as written in C5  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.4481, D=0.0663
    E,I  =C5-D5   <- as written in E5  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.3818, I=16.19874
    F  ='Stata Outputs - All Tree'!K68   <- as written in F5  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0
    G:H  ='Stata Outputs - All Tree'!C68   <- as written in G5  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=23.3141, H=7.11536
    J  ='Stata Outputs - All Tree'!E68   <- as written in J5  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.003
[6] B="Grevillea"
    C:D  ='Stata Outputs - All Tree'!I69   <- as written in C6  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.75, D=0.0936
    E,I  =C6-D6   <- as written in E6  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.6564, I=24.80271
    F  ='Stata Outputs - All Tree'!K69   <- as written in F6  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0
    G:H  ='Stata Outputs - All Tree'!C69   <- as written in G6  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=30.89599, H=6.09328
    J  ='Stata Outputs - All Tree'!E69   <- as written in J6  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0
[7] B="Gesho"
    C:D  ='Stata Outputs - All Tree'!I70   <- as written in C7  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.6247, D=0.2301
    E,I  =C7-D7   <- as written in E7  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.3946, I=23.68088
    F  ='Stata Outputs - All Tree'!K70   <- as written in F7  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0
    G:H  ='Stata Outputs - All Tree'!C70   <- as written in G7  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=39.57442, H=15.89354
    J  ='Stata Outputs - All Tree'!E70   <- as written in J7  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=1e-05
[8] B="Wanza"
    C:D  ='Stata Outputs - All Tree'!I71   <- as written in C8  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.4625, D=0.0428
    E,I  =C8-D8   <- as written in E8  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.4197, I=9.97879
    F  ='Stata Outputs - All Tree'!K71   <- as written in F8  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0
    G:H  ='Stata Outputs - All Tree'!C71   <- as written in G8  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=10.69708, H=0.71829
    J  ='Stata Outputs - All Tree'!E71   <- as written in J8  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0
[9] B="Eucalyptus"
    C:D  ='Stata Outputs - All Tree'!I72   <- as written in C9  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.269, D=0.256
    E,I  =C9-D9   <- as written in E9  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.013, I=-21.30935
    F  ='Stata Outputs - All Tree'!K72   <- as written in F9  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.8026
    G:H  ='Stata Outputs - All Tree'!C72   <- as written in G9  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=96.80513, H=118.11448
    J  ='Stata Outputs - All Tree'!E72   <- as written in J9  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.5352
[10] B="Pine"
    C:D  ='Stata Outputs - All Tree'!I73   <- as written in C10  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0487, D=0.0506
    E,I  =C10-D10   <- as written in E10  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.0019, I=-0.17673
    F  ='Stata Outputs - All Tree'!K73   <- as written in F10  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.9114
    G:H  ='Stata Outputs - All Tree'!C73   <- as written in G10  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=1.00875, H=1.18548
    J  ='Stata Outputs - All Tree'!E73   <- as written in J10  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.72961
[11] B="Kosso"
    C:D  ='Stata Outputs - All Tree'!I74   <- as written in C11  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0, D=0.0009
    E,I  =C11-D11   <- as written in E11  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.0009, I=-0.00264
    F  ='Stata Outputs - All Tree'!K74   <- as written in F11  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.3013
    G:H  ='Stata Outputs - All Tree'!C74   <- as written in G11  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=3e-05, H=0.00267
    J  ='Stata Outputs - All Tree'!E74   <- as written in J11  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.30134
[12] B="Olive"
    C:D  ='Stata Outputs - All Tree'!I75   <- as written in C12  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0275, D=0.0244
    E,I  =C12-D12   <- as written in E12  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.0031, I=-0.00329
    F  ='Stata Outputs - All Tree'!K75   <- as written in F12  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.771
    G:H  ='Stata Outputs - All Tree'!C75   <- as written in G12  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.11767, H=0.12096
    J  ='Stata Outputs - All Tree'!E75   <- as written in J12  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.95457
[13] B="Arzelibanos"
    C:D  ='Stata Outputs - All Tree'!I76   <- as written in C13  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.025, D=0.0138
    E,I  =C13-D13   <- as written in E13  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.0112, I=0.10576
    F  ='Stata Outputs - All Tree'!K76   <- as written in F13  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.469
    G:H  ='Stata Outputs - All Tree'!C76   <- as written in G13  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.30667, H=0.20091
    J  ='Stata Outputs - All Tree'!E76   <- as written in J13  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.64437
[14] B="Moringa"
    C:D  ='Stata Outputs - All Tree'!I77   <- as written in C14  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.004, D=0.001
    E,I  =C14-D14   <- as written in E14  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.003, I=0.0116
    F  ='Stata Outputs - All Tree'!K77   <- as written in F14  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.332
    G:H  ='Stata Outputs - All Tree'!C77   <- as written in G14  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.02346, H=0.01186
    J  ='Stata Outputs - All Tree'!E77   <- as written in J14  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.67343
[15] B="Amerda"
    C:D  ='Stata Outputs - All Tree'!I78   <- as written in C15  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0009, D=0.0008
    E,I  =C15-D15   <- as written in E15  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.0001, I=0.0119
    F  ='Stata Outputs - All Tree'!K78   <- as written in F15  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.9399
    G:H  ='Stata Outputs - All Tree'!C78   <- as written in G15  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.01677, H=0.00487
    J  ='Stata Outputs - All Tree'!E78   <- as written in J15  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.47854
[16] B="Bamboo"
    C:D  ='Stata Outputs - All Tree'!I79   <- as written in C16  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=-0.0001, D=0.0091
    E,I  =C16-D16   <- as written in E16  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.0092, I=-0.07036
    F  ='Stata Outputs - All Tree'!K79   <- as written in F16  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.0656
    G:H  ='Stata Outputs - All Tree'!C79   <- as written in G16  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=-0.00267, H=0.06769
    J  ='Stata Outputs - All Tree'!E79   <- as written in J16  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.0727
[17] B="Neem"
    C:D  ='Stata Outputs - All Tree'!I80   <- as written in C17  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0084, D=0.0105
    E,I  =C17-D17   <- as written in E17  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.0021, I=-0.07951
    F  ='Stata Outputs - All Tree'!K80   <- as written in F17  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.7758
    G:H  ='Stata Outputs - All Tree'!C80   <- as written in G17  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.02504, H=0.10455
    J  ='Stata Outputs - All Tree'!E80   <- as written in J17  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.38362
[18] B="Avocado"
    C:D  ='Stata Outputs - All Tree'!I81   <- as written in C18  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0142, D=0.0095
    E,I  =C18-D18   <- as written in E18  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.0047, I=0.00219
    F  ='Stata Outputs - All Tree'!K81   <- as written in F18  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.5078
    G:H  ='Stata Outputs - All Tree'!C81   <- as written in G18  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.10019, H=0.098
    J  ='Stata Outputs - All Tree'!E81   <- as written in J18  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.97922
[19] B="Mango"
    C:D  ='Stata Outputs - All Tree'!I82   <- as written in C19  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0299, D=0.0308
    E,I  =C19-D19   <- as written in E19  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.0009, I=-0.09181
    F  ='Stata Outputs - All Tree'!K82   <- as written in F19  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.9482
    G:H  ='Stata Outputs - All Tree'!C82   <- as written in G19  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.22517, H=0.31698
    J  ='Stata Outputs - All Tree'!E82   <- as written in J19  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.54813
[20] B="Apple"
    C:D  ='Stata Outputs - All Tree'!I83   <- as written in C20  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.018, D=0.009
    E,I  =C20-D20   <- as written in E20  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.009, I=0.15421
    F  ='Stata Outputs - All Tree'!K83   <- as written in F20  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.3706
    G:H  ='Stata Outputs - All Tree'!C83   <- as written in G20  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.23012, H=0.07591
    J  ='Stata Outputs - All Tree'!E83   <- as written in J20  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.14307
[21] B="Papaya"
    C:D  ='Stata Outputs - All Tree'!I84   <- as written in C21  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0081, D=0.0037
    E,I  =C21-D21   <- as written in E21  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.0044, I=0.02192
    F  ='Stata Outputs - All Tree'!K84   <- as written in F21  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.3131
    G:H  ='Stata Outputs - All Tree'!C84   <- as written in G21  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.04247, H=0.02055
    J  ='Stata Outputs - All Tree'!E84   <- as written in J21  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.46532
[22] B="Coffee"
    C:D  ='Stata Outputs - All Tree'!I85   <- as written in C22  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0723, D=0.0578
    E,I  =C22-D22   <- as written in E22  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.0145, I=-1.00982
    F  ='Stata Outputs - All Tree'!K85   <- as written in F22  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.4703
    G:H  ='Stata Outputs - All Tree'!C85   <- as written in G22  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=2.9167, H=3.92652
    J  ='Stata Outputs - All Tree'!E85   <- as written in J22  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.71196
[23] B="Other"
    C:D  ='Stata Outputs - All Tree'!I86   <- as written in C23  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.0294, D=0.0151
    E,I  =C23-D23   <- as written in E23  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.0143, I=0.01922
    F  ='Stata Outputs - All Tree'!K86   <- as written in F23  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.2514
    G:H  ='Stata Outputs - All Tree'!C86   <- as written in G23  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.6305, H=0.61128
    J  ='Stata Outputs - All Tree'!E86   <- as written in J23  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.9677
[24] G="Treatment" | H="Control"
[25] F="All 1AF trees"
    G:H  =sum(G5:G8)   <- as written in G25  (pattern 1 of 2 in this row)  fmt 0.00
        values: G=104.48159, H=29.82047
    I  =G25-H25   <- as written in I25  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=74.66112
[26] F="All Non-1AF trees"
    G:H  =sum(G9:G23)   <- as written in G26  (pattern 1 of 2 in this row)  fmt 0.00
        values: G=102.446, H=124.86271
    I  =G26-H26   <- as written in I26  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=-22.41671
[27] F="Total Trees"
    G:H  =sum(G25:G26)   <- as written in G27  (pattern 1 of 2 in this row)  fmt 0.00
        values: G=206.92759, H=154.68318
    I  =G27-H27   <- as written in I27  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=52.24441
[28] B="BANJA ONLY"
[29] B="Trees Species Planted" | C="% OAF Planted" | D="% Controls Planted" | E="Difference between OAF and Control in % Planting Species" | F="P>|t| OAF Vs Controls for % Planting Species" | G="OAF Number Planted" | H="Control Number Trees Planted" | I="Difference between OAF and Control in Trees Planted" | J="P>|t| OAF Vs Controls for Trees Planted"
[30] B="Total Trees"
    G:H  ='Stata Outputs - All Tree'!C150   <- as written in G30  (pattern 1 of 3 in this row)  fmt 0.0
        values: G=470.95238, H=193.09615
    I  =G30-H30   <- as written in I30  (pattern 2 of 3 in this row)  fmt 0.0
        values: I=277.85623
    J  ='Stata Outputs - All Tree'!E150   <- as written in J30  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: J=0.12961
[31] B="Decurrens"
    C:D  ='Stata Outputs - All Tree'!I151   <- as written in C31  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.296134, D=0.050606
    E,I  =C31-D31   <- as written in E31  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.245528, I=69.29072
    F  ='Stata Outputs - All Tree'!K151   <- as written in F31  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.002107
    G:H  ='Stata Outputs - All Tree'!C151   <- as written in G31  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=121.40814, H=52.11742
    J  ='Stata Outputs - All Tree'!E151   <- as written in J31  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.44839
[32] B="Grevillea"
    C:D  ='Stata Outputs - All Tree'!I152   <- as written in C32  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.689139, D=0.01202
    E,I  =C32-D32   <- as written in E32  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.677119, I=89.17204
    F  ='Stata Outputs - All Tree'!K152   <- as written in F32  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=1.8e-05
    G:H  ='Stata Outputs - All Tree'!C152   <- as written in G32  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=85.2503, H=-3.92174
    J  ='Stata Outputs - All Tree'!E152   <- as written in J32  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.12385
[33] B="Gesho"
    C:D  ='Stata Outputs - All Tree'!I153   <- as written in C33  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.707181, D=0.174587
    E,I  =C33-D33   <- as written in E33  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.532594, I=21.53687
    F  ='Stata Outputs - All Tree'!K153   <- as written in F33  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.001297
    G:H  ='Stata Outputs - All Tree'!C153   <- as written in G33  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=23.72345, H=2.18658
    J  ='Stata Outputs - All Tree'!E153   <- as written in J33  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=7e-05
[34] B="Wanza"
    C:D  ='Stata Outputs - All Tree'!I154   <- as written in C34  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.398238, D=0.015842
    E,I  =C34-D34   <- as written in E34  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.382396, I=15.25299
    F  ='Stata Outputs - All Tree'!K154   <- as written in F34  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.000125
    G:H  ='Stata Outputs - All Tree'!C154   <- as written in G34  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=14.96854, H=-0.28445
    J  ='Stata Outputs - All Tree'!E154   <- as written in J34  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.00016
[35] B="Eucalyptus"
    C:D  ='Stata Outputs - All Tree'!I155   <- as written in C35  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.327185, D=0.247535
    E,I  =C35-D35   <- as written in E35  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.07965, I=87.39494
    F  ='Stata Outputs - All Tree'!K155   <- as written in F35  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.560248
    G:H  ='Stata Outputs - All Tree'!C155   <- as written in G35  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=214.68617, H=127.29123
    J  ='Stata Outputs - All Tree'!E155   <- as written in J35  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.33696
[36] B="Pine"
    C:D  ='Stata Outputs - All Tree'!I156   <- as written in C36  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.115722, D=0.005883
    E,I  =C36-D36   <- as written in E36  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.109839, I=5.30666
    F  ='Stata Outputs - All Tree'!K156   <- as written in F36  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.315755
    G:H  ='Stata Outputs - All Tree'!C156   <- as written in G36  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=5.35943, H=0.05277
    J  ='Stata Outputs - All Tree'!E156   <- as written in J36  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.33822
[37] B="Kosso"
    C:D  ='Stata Outputs - All Tree'!I157   <- as written in C37  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0, D=0
    E,I  =C37-D37   <- as written in E37  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0, I=0
    F  ='Stata Outputs - All Tree'!K157   <- as written in F37  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=.
    G:H  ='Stata Outputs - All Tree'!C157   <- as written in G37  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=0, H=0
    J  ='Stata Outputs - All Tree'!E157   <- as written in J37  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=.
[38] B="Olive"
    C:D  ='Stata Outputs - All Tree'!I158   <- as written in C38  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.024252, D=0.013381
    E,I  =C38-D38   <- as written in E38  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.010871, I=0.09095
    F  ='Stata Outputs - All Tree'!K158   <- as written in F38  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.413639
    G:H  ='Stata Outputs - All Tree'!C158   <- as written in G38  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=0.19127, H=0.10032
    J  ='Stata Outputs - All Tree'!E158   <- as written in J38  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.49642
[39] B="Arzelibanos"
    C:D  ='Stata Outputs - All Tree'!I159   <- as written in C39  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=-0.00549, D=0.024642
    E,I  =C39-D39   <- as written in E39  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.030132, I=-0.07542
    F  ='Stata Outputs - All Tree'!K159   <- as written in F39  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.268183
    G:H  ='Stata Outputs - All Tree'!C159   <- as written in G39  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=-0.01377, H=0.06165
    J  ='Stata Outputs - All Tree'!E159   <- as written in J39  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.27084
[40] B="Moringa"
    C:D  ='Stata Outputs - All Tree'!I160   <- as written in C40  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0, D=0
    E,I  =C40-D40   <- as written in E40  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0, I=0
    F  ='Stata Outputs - All Tree'!K160   <- as written in F40  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=.
    G:H  ='Stata Outputs - All Tree'!C160   <- as written in G40  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=0, H=0
    J  ='Stata Outputs - All Tree'!E160   <- as written in J40  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=.
[41] B="Amerda"
    C:D  ='Stata Outputs - All Tree'!I161   <- as written in C41  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0, D=0
    E,I  =C41-D41   <- as written in E41  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0, I=0
    F  ='Stata Outputs - All Tree'!K161   <- as written in F41  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=.
    G:H  ='Stata Outputs - All Tree'!C161   <- as written in G41  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=0, H=0
    J  ='Stata Outputs - All Tree'!E161   <- as written in J41  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=.
[42] B="Bamboo"
    C:D  ='Stata Outputs - All Tree'!I162   <- as written in C42  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.278313, D=0.154481
    E,I  =C42-D42   <- as written in E42  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.123832, I=2.68861
    F  ='Stata Outputs - All Tree'!K162   <- as written in F42  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.31229
    G:H  ='Stata Outputs - All Tree'!C162   <- as written in G42  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=3.91181, H=1.2232
    J  ='Stata Outputs - All Tree'!E162   <- as written in J42  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.23459
[43] B="Neem"
    C:D  ='Stata Outputs - All Tree'!I163   <- as written in C43  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0, D=0
    E,I  =C43-D43   <- as written in E43  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0, I=0
    F  ='Stata Outputs - All Tree'!K163   <- as written in F43  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=.
    G:H  ='Stata Outputs - All Tree'!C163   <- as written in G43  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=0, H=0
    J  ='Stata Outputs - All Tree'!E163   <- as written in J43  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=.
[44] B="Avocado"
    C:D  ='Stata Outputs - All Tree'!I164   <- as written in C44  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=-0.00055, D=0.01008
    E,I  =C44-D44   <- as written in E44  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.01063, I=-0.02125
    F  ='Stata Outputs - All Tree'!K164   <- as written in F44  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.306131
    G:H  ='Stata Outputs - All Tree'!C164   <- as written in G44  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=-0.00109, H=0.02016
    J  ='Stata Outputs - All Tree'!E164   <- as written in J44  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.30613
[45] B="Mango"
    C:D  ='Stata Outputs - All Tree'!I165   <- as written in C45  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.009474, D=-0.00013
    E,I  =C45-D45   <- as written in E45  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.009604, I=0.01921
    F  ='Stata Outputs - All Tree'!K165   <- as written in F45  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.26899
    G:H  ='Stata Outputs - All Tree'!C165   <- as written in G45  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=0.01895, H=-0.00026
    J  ='Stata Outputs - All Tree'!E165   <- as written in J45  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.26899
[46] B="Apple"
    C:D  ='Stata Outputs - All Tree'!I166   <- as written in C46  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.139887, D=0.124115
    E,I  =C46-D46   <- as written in E46  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.015772, I=-0.64171
    F  ='Stata Outputs - All Tree'!K166   <- as written in F46  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.860724
    G:H  ='Stata Outputs - All Tree'!C166   <- as written in G46  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=3.69161, H=4.33332
    J  ='Stata Outputs - All Tree'!E166   <- as written in J46  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.85677
[47] B="Papaya"
    C:D  ='Stata Outputs - All Tree'!I167   <- as written in C47  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0, D=0
    E,I  =C47-D47   <- as written in E47  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0, I=0
    F  ='Stata Outputs - All Tree'!K167   <- as written in F47  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=.
    G:H  ='Stata Outputs - All Tree'!C167   <- as written in G47  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=0, H=0
    J  ='Stata Outputs - All Tree'!E167   <- as written in J47  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=.
[48] B="Coffee"
    C:D  ='Stata Outputs - All Tree'!I168   <- as written in C48  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.1793, D=0.102999
    E,I  =C48-D48   <- as written in E48  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.076301, I=-2.11715
    F  ='Stata Outputs - All Tree'!K168   <- as written in F48  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.511527
    G:H  ='Stata Outputs - All Tree'!C168   <- as written in G48  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=7.67783, H=9.79498
    J  ='Stata Outputs - All Tree'!E168   <- as written in J48  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.79958
[49] B="Other"
    C:D  ='Stata Outputs - All Tree'!I169   <- as written in C49  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=-0.00485, D=0.03351
    E,I  =C49-D49   <- as written in E49  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.03836, I=-0.14733
    F  ='Stata Outputs - All Tree'!K169   <- as written in F49  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: F=0.005245
    G:H  ='Stata Outputs - All Tree'!C169   <- as written in G49  (pattern 4 of 5 in this row)  fmt 0.0
        values: G=-0.00693, H=0.1404
    J  ='Stata Outputs - All Tree'!E169   <- as written in J49  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: J=0.02536
[55] B="ALL WOREDAS"
[56] B="Trees Species Planted" | C="% OAF Planted" | D="% Controls Planted" | E="Difference between OAF and Control in % Planting Species" | F="P>|t| OAF Vs Controls for % Planting Species" | G="OAF Number Planted" | H="Control Number Trees Planted" | I="Difference between OAF and Control in Trees Planted" | J="P>|t| OAF Vs Controls for Trees Planted"
[57] B="Total Trees"
    G:H  ='Stata Outputs - All Tree'!C296   <- as written in G57  (pattern 1 of 3 in this row)  fmt 0.00
        values: G=227.63762, H=157.52899
    I  =G57-H57   <- as written in I57  (pattern 2 of 3 in this row)  fmt 0.0
        values: I=70.10863
    J  ='Stata Outputs - All Tree'!E296   <- as written in J57  (pattern 3 of 3 in this row)  fmt 0.000
        values: J=0.06405
[58] B="Decurrens"
    C:D  ='Stata Outputs - All Tree'!I297   <- as written in C58  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.436665, D=0.064134
    E,I  =C58-D58   <- as written in E58  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.372531, I=19.19502
    F  ='Stata Outputs - All Tree'!K297   <- as written in F58  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0
    G:H  ='Stata Outputs - All Tree'!C297   <- as written in G58  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=30.70742, H=11.5124
    J  ='Stata Outputs - All Tree'!E297   <- as written in J58  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.0254
[59] B="Grevillea"
    C:D  ='Stata Outputs - All Tree'!I298   <- as written in C59  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.745428, D=0.086157
    E,I  =C59-D59   <- as written in E59  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.659271, I=29.76366
    F  ='Stata Outputs - All Tree'!K298   <- as written in F59  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0
    G:H  ='Stata Outputs - All Tree'!C298   <- as written in G59  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=35.12867, H=5.36501
    J  ='Stata Outputs - All Tree'!E298   <- as written in J59  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0
[60] B="Gesho"
    C:D  ='Stata Outputs - All Tree'!I299   <- as written in C60  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.631876, D=0.224688
    E,I  =C60-D60   <- as written in E60  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.407188, I=23.74752
    F  ='Stata Outputs - All Tree'!K299   <- as written in F60  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0
    G:H  ='Stata Outputs - All Tree'!C299   <- as written in G60  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=38.37764, H=14.63012
    J  ='Stata Outputs - All Tree'!E299   <- as written in J60  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0
[61] B="Wanza"
    C:D  ='Stata Outputs - All Tree'!I300   <- as written in C61  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.462569, D=0.038225
    E,I  =C61-D61   <- as written in E61  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.424344, I=10.23862
    F  ='Stata Outputs - All Tree'!K300   <- as written in F61  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0
    G:H  ='Stata Outputs - All Tree'!C300   <- as written in G61  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=10.84739, H=0.60877
    J  ='Stata Outputs - All Tree'!E300   <- as written in J61  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0
[62] B="Eucalyptus"
    C:D  ='Stata Outputs - All Tree'!I301   <- as written in C62  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.274906, D=0.253903
    E,I  =C62-D62   <- as written in E62  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.021003, I=-10.59524
    F  ='Stata Outputs - All Tree'!K301   <- as written in F62  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.668325
    G:H  ='Stata Outputs - All Tree'!C301   <- as written in G62  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=107.23456, H=117.8298
    J  ='Stata Outputs - All Tree'!E301   <- as written in J62  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.74227
[63] B="Pine"
    C:D  ='Stata Outputs - All Tree'!I302   <- as written in C63  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.053185, D=0.047657
    E,I  =C63-D63   <- as written in E63  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.005528, I=0.23064
    F  ='Stata Outputs - All Tree'!K302   <- as written in F63  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.741352
    G:H  ='Stata Outputs - All Tree'!C302   <- as written in G63  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=1.33883, H=1.10819
    J  ='Stata Outputs - All Tree'!E302   <- as written in J63  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.69121
[64] B="Kosso"
    C:D  ='Stata Outputs - All Tree'!I303   <- as written in C64  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=-1e-05, D=0.000833
    E,I  =C64-D64   <- as written in E64  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.000843, I=-0.00253
    F  ='Stata Outputs - All Tree'!K303   <- as written in F64  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.296186
    G:H  ='Stata Outputs - All Tree'!C303   <- as written in G64  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=-3e-05, H=0.0025
    J  ='Stata Outputs - All Tree'!E303   <- as written in J64  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.29619
[65] B="Olive"
    C:D  ='Stata Outputs - All Tree'!I304   <- as written in C65  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.027558, D=0.02318
    E,I  =C65-D65   <- as written in E65  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.004378, I=0.00523
    F  ='Stata Outputs - All Tree'!K304   <- as written in F65  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.661081
    G:H  ='Stata Outputs - All Tree'!C304   <- as written in G65  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.12397, H=0.11874
    J  ='Stata Outputs - All Tree'!E304   <- as written in J65  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.92448
[66] B="Arzelibanos"
    C:D  ='Stata Outputs - All Tree'!I305   <- as written in C66  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.023019, D=0.01419
    E,I  =C66-D66   <- as written in E66  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.008829, I=0.10177
    F  ='Stata Outputs - All Tree'!K305   <- as written in F66  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.544435
    G:H  ='Stata Outputs - All Tree'!C305   <- as written in G66  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.2856, H=0.18383
    J  ='Stata Outputs - All Tree'!E305   <- as written in J66  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.64166
[67] B="Moringa"
    C:D  ='Stata Outputs - All Tree'!I306   <- as written in C67  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.003676, D=0.000898
    E,I  =C67-D67   <- as written in E67  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.002778, I=0.0111
    F  ='Stata Outputs - All Tree'!K306   <- as written in F67  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.328317
    G:H  ='Stata Outputs - All Tree'!C306   <- as written in G67  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.02175, H=0.01065
    J  ='Stata Outputs - All Tree'!E306   <- as written in J67  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.66089
[68] B="Amerda"
    C:D  ='Stata Outputs - All Tree'!I307   <- as written in C68  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.000842, D=0.00072
    E,I  =C68-D68   <- as written in E68  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.000122, I=0.01152
    F  ='Stata Outputs - All Tree'!K307   <- as written in F68  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.902168
    G:H  ='Stata Outputs - All Tree'!C307   <- as written in G68  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.01568, H=0.00416
    J  ='Stata Outputs - All Tree'!E307   <- as written in J68  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.46544
[69] B="Bamboo"
    C:D  ='Stata Outputs - All Tree'!I308   <- as written in C69  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.022447, D=0.021391
    E,I  =C69-D69   <- as written in E69  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.001056, I=0.13113
    F  ='Stata Outputs - All Tree'!K308   <- as written in F69  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.941619
    G:H  ='Stata Outputs - All Tree'!C308   <- as written in G69  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.30509, H=0.17396
    J  ='Stata Outputs - All Tree'!E308   <- as written in J69  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.51511
[70] B="Neem"
    C:D  ='Stata Outputs - All Tree'!I309   <- as written in C70  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.007738, D=0.009589
    E,I  =C70-D70   <- as written in E70  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=-0.001851, I=-0.07244
    F  ='Stata Outputs - All Tree'!K309   <- as written in F70  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.791469
    G:H  ='Stata Outputs - All Tree'!C309   <- as written in G70  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.02306, H=0.0955
    J  ='Stata Outputs - All Tree'!E309   <- as written in J70  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.38605
[71] B="Avocado"
    C:D  ='Stata Outputs - All Tree'!I310   <- as written in C71  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.013063, D=0.0095
    E,I  =C71-D71   <- as written in E71  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.003563, I=0.00295
    F  ='Stata Outputs - All Tree'!K310   <- as written in F71  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.591613
    G:H  ='Stata Outputs - All Tree'!C310   <- as written in G71  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.0931, H=0.09015
    J  ='Stata Outputs - All Tree'!E310   <- as written in J71  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.9697
[72] B="Mango"
    C:D  ='Stata Outputs - All Tree'!I311   <- as written in C72  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.028496, D=0.027902
    E,I  =C72-D72   <- as written in E72  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.000594, I=-0.07519
    F  ='Stata Outputs - All Tree'!K311   <- as written in F72  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.963351
    G:H  ='Stata Outputs - All Tree'!C311   <- as written in G72  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.2114, H=0.28659
    J  ='Stata Outputs - All Tree'!E311   <- as written in J72  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.59414
[73] B="Apple"
    C:D  ='Stata Outputs - All Tree'!I312   <- as written in C73  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.027328, D=0.019323
    E,I  =C73-D73   <- as written in E73  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.008005, I=-0.06674
    F  ='Stata Outputs - All Tree'!K312   <- as written in F73  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.543149
    G:H  ='Stata Outputs - All Tree'!C312   <- as written in G73  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.44505, H=0.51179
    J  ='Stata Outputs - All Tree'!E312   <- as written in J73  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.88528
[74] B="Papaya"
    C:D  ='Stata Outputs - All Tree'!I313   <- as written in C74  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.007561, D=0.00321
    E,I  =C74-D74   <- as written in E74  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.004351, I=0.02165
    F  ='Stata Outputs - All Tree'!K313   <- as written in F74  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.290986
    G:H  ='Stata Outputs - All Tree'!C313   <- as written in G74  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.03971, H=0.01806
    J  ='Stata Outputs - All Tree'!E313   <- as written in J74  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.44365
[75] B="Coffee"
    C:D  ='Stata Outputs - All Tree'!I314   <- as written in C75  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.080117, D=0.062485
    E,I  =C75-D75   <- as written in E75  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.017632, I=-1.15859
    F  ='Stata Outputs - All Tree'!K314   <- as written in F75  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.460597
    G:H  ='Stata Outputs - All Tree'!C314   <- as written in G75  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=3.28683, H=4.44542
    J  ='Stata Outputs - All Tree'!E314   <- as written in J75  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.66901
[76] B="Other"
    C:D  ='Stata Outputs - All Tree'!I315   <- as written in C76  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.027051, D=0.016341
    E,I  =C76-D76   <- as written in E76  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.01071, I=0.02063
    F  ='Stata Outputs - All Tree'!K315   <- as written in F76  (pattern 3 of 5 in this row)  fmt 0.0000
        values: F=0.353425
    G:H  ='Stata Outputs - All Tree'!C315   <- as written in G76  (pattern 4 of 5 in this row)  fmt 0.00
        values: G=0.58507, H=0.56444
    J  ='Stata Outputs - All Tree'!E315   <- as written in J76  (pattern 5 of 5 in this row)  fmt 0.000
        values: J=0.96195
```
