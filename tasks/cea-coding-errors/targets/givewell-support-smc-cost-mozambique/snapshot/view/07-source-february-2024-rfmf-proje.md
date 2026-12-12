# Source February 2024 RFMF proje

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Room for more funding analysis, 2024" | L="(added by GiveWell) % of total"
[2] A="Budget line" | B="2023/24 round" | K="Notes"
[3] E="2023 costs" | H="2024 costs"
[4] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Share of total cost" | F="Cost per child and cycle" | G="Total" | H="Share of total cost" | I="Cost per child and cycle" | J="Total"
[5] A="Staff"
    B:C,G,J  entered values: B=1499827.35, C=0, G=398726.0543, J=398726.0543  fmt #,##0
    D  =(B5*4)+(C5*5)   <- as written in D5  (pattern 1 of 4 in this row)  fmt #,##0
        values: D=5999309.4
    E  entered values: E=0.5  fmt #,##0.00
    F,I  =G5/$D$5   <- as written in F5  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: F=0.06646199216, I=0.06646199216
    H  =1-E5   <- as written in H5  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: H=0.5
    L  =sum(G5,J5)/sum($G$10,$J$10)   <- as written in L5  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.07123360668
    K  EMPTY (no value, no formula)
[6] A="SMC medicines & freight"
    E  entered values: E=1  fmt 0.00
    F,I  =G6/$D$5   <- as written in F6  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=0.2650895531, I=0
    G,J  entered values: G=1590354.248, J=0  fmt #,##0
    H  =1-E6   <- as written in H6  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: H=0
    L  =sum(G6,J6)/sum($G$10,$J$10)   <- as written in L6  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.1420607805
    K  EMPTY (no value, no formula)
[7] A="Other commodities"
    E  entered values: E=0.4038862456  fmt 0.00
    F,I  =G7/$D$5   <- as written in F7  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=0.07918078037, I=0.1168664513
    G,J  entered values: G=475030, J=701118  fmt #,##0
    H  =1-E7   <- as written in H7  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: H=0.5961137544
    L  =sum(G7,J7)/sum($G$10,$J$10)   <- as written in L7  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.1050611857
    K  EMPTY (no value, no formula)
[8] A="SMC delivery"
    E  entered values: E=0.326025741  fmt 0.00
    F,I  =G8/$D$5   <- as written in F8  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=0.4047337519, I=0.8366828022
    G,J  entered values: G=2428123.002, J=5019519  fmt #,##0
    H  =1-E8   <- as written in H8  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: H=0.673974259
    L  =sum(G8,J8)/sum($G$10,$J$10)   <- as written in L8  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.6652718017
    K  EMPTY (no value, no formula)
[9] A="MC operations"
    E  entered values: E=0.5  fmt 0.00
    F,I  =G9/$D$5   <- as written in F9  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=0.01527589794, I=0.01527589794
    G,J  entered values: G=91644.83809, J=91644.83809  fmt #,##0
    H  =1-E9   <- as written in H9  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: H=0.5
    L  =sum(G9,J9)/sum($G$10,$J$10)   <- as written in L9  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.01637262547
    K  EMPTY (no value, no formula)
[10] A="TOTAL"
    F:G,I:J  =SUM(F5:F9)   <- as written in F10  fmt #,##0.00
        values: F=0.8307419754, G=4983878.142, I=1.035287144, J=6211007.892
    H  EMPTY (no value, no formula)
[12] A="Budget line" | B="2024/2025 round"
[13] E="2024 costs" | H="2025 costs" | K="Notes"
[14] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Share of total cost" | F="Cost per child and cycle" | G="Total" | H="Share of total cost" | I="Cost per child and cycle" | J="Total"
[15] A="Staff" | K="Staff cost will remain stable despite addition of 5th cycle, resulting in a 25% reduction in unit cost"
    B  entered values: B=0  fmt #,##0
    C  =B5*1.03   <- as written in C15  (pattern 1 of 8 in this row)  fmt #,##0
        values: C=1544822.171
    D  =(B15*4)+(C15*5)   <- as written in D15  (pattern 2 of 8 in this row)  fmt #,##0
        values: D=7724110.853
    E  =E5   <- as written in E15  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: E=0.5
    F,I  =F5*0.8   <- as written in F15  (pattern 4 of 8 in this row)  fmt #,##0.00
        values: F=0.05316959373, I=0.05316959373
    G  =D15*F15   <- as written in G15  (pattern 5 of 8 in this row)  fmt #,##0
        values: G=410687.8359
    H  =1-E15   <- as written in H15  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: H=0.5
    J  =D15*I15   <- as written in J15  (pattern 7 of 8 in this row)  fmt #,##0
        values: J=410687.8359
    L  =sum(G15,J15)/sum($G$20,$J$20)   <- as written in L15  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.06885854424
[16] A="SMC medicines & freight" | K="Unit cost remains unchanged"
    E:F,I  =E6   <- as written in E16  (pattern 1 of 5 in this row)  fmt #,##0.00
        values: E=1, F=0.2650895531, I=0
    G  =D15*F16   <- as written in G16  (pattern 2 of 5 in this row)  fmt #,##0
        values: G=2047581.094
    H  =1-E16   <- as written in H16  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: H=0
    J  =D15*I16   <- as written in J16  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=0
    L  =sum(G16,J16)/sum($G$20,$J$20)   <- as written in L16  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0.1716552586
[17] A="Other commodities" | K="Cost savings as SMC becomes more established resulting in 20% reduction in unit cost"
    E  =E7   <- as written in E17  (pattern 1 of 5 in this row)  fmt #,##0.00
        values: E=0.4038862456
    F,H:I  =F7*0.8   <- as written in F17  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: F=0.0633446243, H=0.4768910035, I=0.09349316106
    G  =D15*F17   <- as written in G17  (pattern 3 of 5 in this row)  fmt #,##0
        values: G=489280.9
    J  =D15*I17   <- as written in J17  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=722151.54
    L  =sum(G17,J17)/sum($G$20,$J$20)   <- as written in L17  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0.1015582481
[18] A="SMC delivery" | K="Cost savings as SMC becomes more established resulting in 20% reduction in unit cost"
    E  =E8   <- as written in E18  (pattern 1 of 6 in this row)  fmt #,##0.00
        values: E=0.326025741
    F,I  =F8*0.8   <- as written in F18  (pattern 2 of 6 in this row)  fmt #,##0.00
        values: F=0.3237870015, I=0.6693462418
    G  =D15*F18   <- as written in G18  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=2500966.692
    H  =1-E18   <- as written in H18  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: H=0.673974259
    J  =D15*I18   <- as written in J18  (pattern 5 of 6 in this row)  fmt #,##0
        values: J=5170104.57
    L  =sum(G18,J18)/sum($G$20,$J$20)   <- as written in L18  (pattern 6 of 6 in this row)  fmt 0%
        values: L=0.6430903885
[19] A="MC operations" | K="Operational costs will remain relatively stable, resulting in a 25% reduction in unit cost"
    E  =E9   <- as written in E19  (pattern 1 of 6 in this row)  fmt #,##0.00
        values: E=0.5
    F,I  =F9*0.75   <- as written in F19  (pattern 2 of 6 in this row)  fmt #,##0.00
        values: F=0.01145692345, I=0.01145692345
    G  =D15*F19   <- as written in G19  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=88494.54678
    H  =1-E19   <- as written in H19  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: H=0.5
    J  =D15*I19   <- as written in J19  (pattern 5 of 6 in this row)  fmt #,##0
        values: J=88494.54678
    L  =sum(G19,J19)/sum($G$20,$J$20)   <- as written in L19  (pattern 6 of 6 in this row)  fmt 0%
        values: L=0.01483756063
[20] A="TOTAL"
    F:G,I:J  =SUM(F15:F19)   <- as written in F20  fmt #,##0.00
        values: F=0.716847696, G=5537011.069, I=0.82746592, J=6391438.493
    H  EMPTY (no value, no formula)
[22] A="Budget line" | B="2025/2026 round" | K="Notes"
[23] E="2025 costs" | H="2026 costs"
[24] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Share of total cost" | F="Cost per child and cycle" | G="Total" | H="Share of total cost" | I="Cost per child and cycle" | J="Total"
[25] A="Staff" | K="Unit cost remains unchanged"
    B  entered values: B=0  fmt #,##0
    C  =C15*1.03   <- as written in C25  (pattern 1 of 7 in this row)  fmt #,##0
        values: C=1591166.836
    D  =(B25*4)+(C25*5)   <- as written in D25  (pattern 2 of 7 in this row)  fmt #,##0
        values: D=7955834.178
    E:F,I  =E15   <- as written in E25  (pattern 3 of 7 in this row)  fmt #,##0.00
        values: E=0.5, F=0.05316959373, I=0.05316959373
    G  =$D$25*F25   <- as written in G25  (pattern 4 of 7 in this row)  fmt #,##0
        values: G=423008.471
    H  =1-E25   <- as written in H25  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: H=0.5
    J  =D25*I25   <- as written in J25  (pattern 6 of 7 in this row)  fmt #,##0
        values: J=423008.471
    L  =sum(G25,J25)/sum($G$30,$J$30)   <- as written in L25  (pattern 7 of 7 in this row)  fmt 0%
        values: L=0.08090817698
[26] A="SMC medicines & freight" | K="Unit cost remains unchanged"
    E:F,I  =E16   <- as written in E26  (pattern 1 of 5 in this row)  fmt #,##0.00
        values: E=1, F=0.2650895531, I=0
    G  =$D$25*F26   <- as written in G26  (pattern 2 of 5 in this row)  fmt #,##0
        values: G=2109008.526
    H  =1-E26   <- as written in H26  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: H=0
    J  =D25*I26   <- as written in J26  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=0
    L  =sum(G26,J26)/sum($G$30,$J$30)   <- as written in L26  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0.2016934019
[27] A="Other commodities" | K="Cost savings as SMC becomes more established resulting in a further 20% reduction in unit cost"
    E  =E17   <- as written in E27  (pattern 1 of 6 in this row)  fmt #,##0.00
        values: E=0.4038862456
    F,I  =F17*0.8   <- as written in F27  (pattern 2 of 6 in this row)  fmt #,##0.00
        values: F=0.05067569944, I=0.07479452885
    G  =$D$25*F27   <- as written in G27  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=403167.4616
    H  =1-E27   <- as written in H27  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: H=0.5961137544
    J  =D25*I27   <- as written in J27  (pattern 5 of 6 in this row)  fmt #,##0
        values: J=595052.869
    L  =sum(G27,J27)/sum($G$30,$J$30)   <- as written in L27  (pattern 6 of 6 in this row)  fmt 0%
        values: L=0.09546403051
[28] A="SMC delivery" | K="Cost savings as SMC becomes more established resulting in a further 20% reduction in unit cost"
    E  =E18   <- as written in E28  (pattern 1 of 6 in this row)  fmt #,##0.00
        values: E=0.326025741
    F,I  =F18*0.8   <- as written in F28  (pattern 2 of 6 in this row)  fmt #,##0.00
        values: F=0.2590296012, I=0.5354769934
    G  =$D$25*F28   <- as written in G28  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=2060796.554
    H  =1-E28   <- as written in H28  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: H=0.673974259
    J  =D25*I28   <- as written in J28  (pattern 5 of 6 in this row)  fmt #,##0
        values: J=4260166.166
    L  =sum(G28,J28)/sum($G$30,$J$30)   <- as written in L28  (pattern 6 of 6 in this row)  fmt 0%
        values: L=0.6045003889
[29] A="MC operations" | K="Unit cost remains unchanged"
    E:F,I  =E19   <- as written in E29  (pattern 1 of 5 in this row)  fmt #,##0.00
        values: E=0.5, F=0.01145692345, I=0.01145692345
    G  =$D$25*F29   <- as written in G29  (pattern 2 of 5 in this row)  fmt #,##0
        values: G=91149.38318
    H  =1-E29   <- as written in H29  (pattern 3 of 5 in this row)  fmt #,##0.00
        values: H=0.5
    J  =D25*I29   <- as written in J29  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=91149.38318
    L  =sum(G29,J29)/sum($G$30,$J$30)   <- as written in L29  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0.01743400175
[30] A="TOTAL"
    F:G,I:J  =SUM(F25:F29)   <- as written in F30  fmt #,##0.00
        values: F=0.6394213709, G=5087130.397, I=0.6748980394, J=5369376.889
    H  EMPTY (no value, no formula)
[32] A="Budget line" | B="2026/2027 round" | K="Notes"
[33] E="2026 costs" | H="2027 costs"
[34] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Share of total cost" | F="Cost per child and cycle" | G="Total" | H="Share of total cost" | I="Cost per child and cycle" | J="Total"
[35] A="Staff" | K="Unit cost remains unchanged"
    B  entered values: B=0  fmt #,##0
    C  =C25*1.03   <- as written in C35  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=1638901.841
    D  =(B35*4)+(C35*5)   <- as written in D35  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=8194509.203
    E:F  =E25   <- as written in E35  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.5, F=0.05316959373
    G  =$D$25*F35   <- as written in G35  (pattern 4 of 4 in this row)  fmt #,##0
        values: G=423008.471
[36] A="SMC medicines & freight" | K="Unit cost remains unchanged"
    E:F  =E26   <- as written in E36  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: E=1, F=0.2650895531
    G  =$D$25*F36   <- as written in G36  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=2109008.526
[37] A="Other commodities" | K="Cost savings as SMC becomes more established resulting in a further 10% reduction in unit cost"
    E  =E27   <- as written in E37  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: E=0.4038862456
    F  =F27*0.9   <- as written in F37  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.0456081295
    G  =$D$25*F37   <- as written in G37  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=362850.7154
[38] A="SMC delivery" | K="Cost savings as SMC becomes more established resulting in a further 10% reduction in unit cost"
    E  =E28   <- as written in E38  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: E=0.326025741
    F  =F28*0.9   <- as written in F38  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=0.2331266411
    G  =$D$25*F38   <- as written in G38  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=1854716.899
[39] A="MC operations" | K="Unit cost remains unchanged"
    E:F  =E29   <- as written in E39  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: E=0.5, F=0.01145692345
    G  =$D$25*F39   <- as written in G39  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=91149.38318
[40] A="TOTAL"
    F:G  =SUM(F35:F39)   <- as written in F40  fmt #,##0.00
        values: F=0.6084508408, G=4840733.995
```
