# Baseline

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? This tab calculates our best guess of baseline consumption of GiveDirectly's recipients in the 5 countries they have live Poverty Relief programs"
[2] A="Notes: latest consumption surveys sourced from World Bank PIP" | B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda" | G="Notes"
[3] A="Demographics"
[4] A="Average rural household size"
    B:F  entered values: B=4.2, C=4.5, D=4.4, E=4.3, F=4.8
[6] A="Consumption - Government consumption survey data" [note]
[7] A="Annual consumption per adult equivalent in lowest quintile (local currency, latest year available)"
    B  =SUM(3398*12)*(32088/41428)   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=31582.9943
    E  entered values: E=86000  fmt #,##0
    F  =sum(36758*12)   <- as written in F7  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=441096
    C:D  EMPTY (no value, no formula)
[8] A="Step 1: convert from adult equivalent to per capita terms"
[9] A="Implied adjustment to get measures in per capita terms"
    B,E:F  =Equivalence!B90   <- as written in B9  fmt 0%
        values: B=0.8491218725, E=0.9254366026, F=0.9211945711
    C:D  EMPTY (no value, no formula)
[10] A="Annual consumption per capita in lowest quintile (local currency, latest year available)"
    B,E:F  =B7*B9   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=26817.81126, E=79587.54783, F=406335.2405
    C  entered values: C=76823  fmt #,##0
    D  =224*12   <- as written in D10  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2688
[11] A="Year data was collected"
    B:F  entered values: B=2021, C=2019, D=2019, E=2016, F=2019
[12] A="Year prices are expressed in"
    B:F  entered values: B=2021, C=2019, D=2019, E=2014, F=2010
[13] A="Step 2: account for economic growth since data collection year"
[14] A="Years since data collection"
    B:F  =2024-B11   <- as written in B14  fmt #,##0
        values: B=3, C=5, D=5, E=8, F=5
[15] A="Estimated consumption growth per year" [note]
    B:F  entered values: B=0.02, C=0.01, D=0.01, E=0.02, F=0.02  fmt 0%
[16] A="Estimated annual consumption per capita in lowest quintile (local currency, 2024, not PPP adjusted)"
    B:F  =B10*(1+B15)^B14   <- as written in B16  fmt #,##0
        values: B=28459.27585, C=80741.74508, D=2825.115015, E=93249.49702, F=448626.9387
[17] A="Step 3: covert to USD"
[18] A="Official exchange rate in 2017" | G="NB: this is the nominal exchange rate" [note]
    B:F  =INDEX(WB!$E$13:$BO$17,MATCH(B$2,WB!$A$13:$A$17,0),MATCH(2017,WB!$E$12:$BO$12,0))   <- as written in B18  fmt #,##0.0
        values: B=103.41, C=730.2725, D=63.58432, E=831.5543, F=3611.224
[19] A="LCU conversion factor in 2017" | G="This takes into account cost-of-living differentials"
    B:F  =INDEX(WB!$E$4:$BO$8,MATCH(B$2,WB!$A$4:$A$8,0),MATCH(2017,WB!$E$3:$BO$3,0))   <- as written in B19  fmt #,##0.0
        values: B=43.65147, C=249.1049, D=22.6119, E=297.6189, F=1219.186
[20] A="Annual consumption per capita (nominal USD 2017)"
    B:F  =B16/B18   <- as written in B20  fmt "$"#,##0
        values: B=275.2081603, C=110.5638581, D=44.43100146, E=112.1387948, F=124.2312686
[21] A="Bottom quintile annual consumption per capita (2017 PPP)"
    B:F  =B16/B19   <- as written in B21  fmt "$"#,##0
        values: B=651.9660358, C=324.1274864, D=124.9393025, E=313.3184654, F=367.9725151
[22] A="Implied PPP adjustment"
    B:C,E:F  =B21/B20   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=2.368992384, C=2.931586251, E=2.794023834, F=2.961995955
    D  =D18/D19   <- as written in D22  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=2.81198484
[24] A="Consumption - RCT data"
[25] A="Annual consumption per capita (nominal)"
    C  =((13.96+19.18)/C4)*12   <- as written in C25  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=88.37333333
    E  =10.7*12   <- as written in E25  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=128.4
[26] A="Year this esimate comes from"
    B:C,E:F  entered values: B=2014, C=2019, E=2016, F=2016
    D  EMPTY (no value, no formula)
[27] A="Annual consumption per capita (PPP adjusted, year of data collection)"
    B  =2536/B4   <- as written in B27  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=603.8095238
    C,E  =C25*C22   <- as written in C27  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=259.074049, E=358.7526603
    F  =2828/F4   <- as written in F27  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=589.1666667
    D  EMPTY (no value, no formula)
[28] A="Years since data collection"
    B:C,E:F  =2024-B26   <- as written in B28  fmt #,##0
        values: B=10, C=5, E=8, F=8
    D  EMPTY (no value, no formula)
[29] A="Estimated annual consumption per capita (PPP adjusted, 2024)"
    B:C,E:F  =B27*(1+B15)^B28   <- as written in B29  fmt "$"#,##0
        values: B=736.0404403, C=272.2894292, E=420.3359199, F=690.302652
    D  EMPTY (no value, no formula)
[30] A="Estimated annual consumption per capita (USD, 2024)"
    B:C,E:F  =B29/B22   <- as written in B30  fmt "$"#,##0
        values: B=310.697681, C=92.88126149, E=150.4410645, F=233.0532055
    D  EMPTY (no value, no formula)
[32] A="Best guess"
[33] A="Bottom quintile consumption estimates implied by government surveys"
    B:F  =B21   <- as written in B33  fmt "$"#,##0
        values: B=651.9660358, C=324.1274864, D=124.9393025, E=313.3184654, F=367.9725151
[34] A="RCT estimates"
    B:F  =B29   <- as written in B34  fmt "$"#,##0
        values: B=736.0404403, C=272.2894292, D=, E=420.3359199, F=690.302652
[35] A="Ad hoc adjustment to government consumption estimates" [note]
    B:F  entered values: B=1, C=1.45, D=3.6, E=1.7, F=1.7  fmt 0%
[36] A="Best-guess of consumption of GiveDirectly recipients (2017 PPP)"
    B:F  =B33*B35   <- as written in B36  fmt "$"#,##0
        values: B=651.9660358, C=469.9848552, D=449.7814891, E=532.6413912, F=625.5532756
[37]
    B:F  =B36/B22   <- as written in B37  fmt "$"#,##0
        values: B=275.2081603, C=160.3175943, D=159.9516053, E=190.6359512, F=211.1931566
[38] A="Size of transfer"
[39] A="Size of transfer (nominal USD)"
    B:F  entered values: B=1000, C=1000, D=1000, E=1000, F=1000  fmt "$"#,##0
[40] A="Size of transfer (2017 PPP)" | G="Intuition: $1k 'goes further' in different countries"
    B:F  =B22*B39   <- as written in B40  fmt "$"#,##0
        values: B=2368.992384, C=2931.586251, D=2811.98484, E=2794.023834, F=2961.995955
[44] A="Compared to absolute poverty benchmarks"
[45] A="Absolute poverty line (2017 prices)" [note]
    B:F  entered values: B=2.15, C=2.15, D=2.15, E=2.15, F=2.15  fmt "$"#,##0.00
[46] A="Estimated requirement to meet basic calorific needs (2017 prices)" [note]
    B:F  entered values: B=0.83, C=0.83, D=0.83, E=0.83, F=0.83  fmt "$"#,##0.00
[47] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[48] A="Implied consumption per day (current best guess)"
    B:F  =B36/365   <- as written in B48  fmt "$"#,##0.00
        values: B=1.786208317, C=1.28762974, D=1.232278052, E=1.459291483, F=1.713844591
[49] A="Implied poverty gap"
    B:F  =(B45-B48)/B45   <- as written in B49  fmt 0%
        values: B=0.1692054338, C=0.4011024463, D=0.4268474176, E=0.3212597755, F=0.2028629811
[51] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda" | G="Kenya" | H="Malawi" | I="Mozambique" | J="Rwanda" | K="Uganda"
[52] A="Best guess of consumption per capita of GiveDirectly recipients"
    B:F  =B36   <- as written in B52  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=651.9660358, C=469.9848552, D=449.7814891, E=532.6413912, F=625.5532756
    G:K  =B52/$B52   <- as written in G52  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1, H=0.7208732195, I=0.6898848473, J=0.8169772073, K=0.9594875211
[53] A="PIP median consumption estimates (per day)"
    B  =WB!S88   <- as written in B53  (pattern 1 of 6 in this row)  fmt "$"#,##0.00
        values: B=3.098574
    C  =WB!S96   <- as written in C53  (pattern 2 of 6 in this row)  fmt "$"#,##0.00
        values: C=1.533903
    D  =WB!S93   <- as written in D53  (pattern 3 of 6 in this row)  fmt "$"#,##0.00
        values: D=1.293979
    E  =WB!S100   <- as written in E53  (pattern 4 of 6 in this row)  fmt "$"#,##0.00
        values: E=2.073805
    F  =WB!S111   <- as written in F53  (pattern 5 of 6 in this row)  fmt "$"#,##0.00
        values: F=2.43913
    G:K  =B53/$B53   <- as written in G53  (pattern 6 of 6 in this row)  fmt 0%
        values: G=1, H=0.4950351355, I=0.4176046788, J=0.6692772224, K=0.787178231
[54] A="GDP per capita"
    B  =WB!BP22   <- as written in B54  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=5699.82119
    C  =WB!BP23   <- as written in C54  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=1493.66314
    D  =WB!BP24   <- as written in D54  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=1683.45859
    E  =WB!BP25   <- as written in E54  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: E=3029.58809
    F  =WB!BP26   <- as written in F54  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: F=2792.53341
    G:K  =B54/$B54   <- as written in G54  (pattern 6 of 6 in this row)  fmt 0%
        values: G=1, H=0.2620543856, I=0.2953528776, J=0.5315233564, K=0.4899335114
[55] A="% of people not living in multidimensional poverty"
    B  =1-WB!C32   <- as written in B55  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.546
    C  =1-WB!C33   <- as written in C55  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.217
    E  =1-WB!C35   <- as written in E55  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.426
    F  =1-WB!C36   <- as written in F55  (pattern 4 of 5 in this row)  fmt 0%
        values: F=0.477
    G:H,J:K  =B55/$B55   <- as written in G55  (pattern 5 of 5 in this row)  fmt 0%
        values: G=1, H=0.3974358974, J=0.7802197802, K=0.8736263736
    D,I  EMPTY (no value, no formula)
[56] A="% of children not stunted"
    B  =1-WB!C41   <- as written in B56  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.806
    C  =1-WB!C42   <- as written in C56  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.63
    D  =1-WB!C43   <- as written in D56  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.622
    E  =1-WB!C44   <- as written in E56  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.674
    F  =1-WB!C45   <- as written in F56  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.721
    G:K  =B56/$B$56   <- as written in G56  (pattern 6 of 6 in this row)  fmt 0%
        values: G=1, H=0.7816377171, I=0.7717121588, J=0.8362282878, K=0.8945409429
[59] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[60] A="Government survey estimates"
    B:F  =B21   <- as written in B60  fmt "$"#,##0
        values: B=651.9660358, C=324.1274864, D=124.9393025, E=313.3184654, F=367.9725151
[61] A="RCT estimates"
    B:F  =B29   <- as written in B61  fmt "$"#,##0
        values: B=736.0404403, C=272.2894292, D=, E=420.3359199, F=690.302652
[62] A="GiveWell best-guess"
    B:F  =B36   <- as written in B62  fmt "$"#,##0
        values: B=651.9660358, C=469.9848552, D=449.7814891, E=532.6413912, F=625.5532756
[82] B="Kenya (old)" | C="Kenya" | D="Malawi" | E="Mozambique" | F="Rwanda" | G="Uganda"
[83]
    B:G  entered values: B=670, C=651.9660358, D=469.9848552, E=449.7814891, F=532.6413912, G=625.5532756  fmt "$"#,##0
[84] A="GiveWell best-guess"
    B:G  =B83/365   <- as written in B84  fmt "$"#,##0.00
        values: B=1.835616438, C=1.786208317, D=1.28762974, E=1.232278052, F=1.459291483, G=1.713844591
```
