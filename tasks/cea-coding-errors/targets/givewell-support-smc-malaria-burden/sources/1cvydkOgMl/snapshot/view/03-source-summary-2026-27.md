# Source Summary 2026-27

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Chad budget 2026-27"
[2] A="Budget item" | C="% of total (added by GiveWell)" | E="% of total (added by GiveWell)" | F="TOTAL" | G="% of total (added by GiveWell)"
    B,D  entered values: B=2026, D=2027
[3] A="Malaria Consortium staff"
[4] A="Staff & consultants"
    B  ='Source 2026 Budget'!B4   <- as written in B4  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=282887.6041
    C,E,G  =B4/B$42   <- as written in C4  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.07241762964, E=0.1175370375, G=0.09860539205
    D  ='Source 2027 Budget'!B4   <- as written in D4  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=635117.493
    F  =SUM(B4:D4)   <- as written in F4  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=918005.1696
[5] A="Sub-total"
    B,D  =B4   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=282887.6041, D=635117.493
    C,E,G  =B5/B$42   <- as written in C5  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.07241762964, E=0.1175370375, G=0.09860539205
    F  =SUM(B5:D5)   <- as written in F5  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=918005.1696
[7] A="Medicines & freight"
[8] A="Medicines"
    B  ='Source 2026 Budget'!B8   <- as written in B8  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=982533.8343
    C,E,G  =B8/B$42   <- as written in C8  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2515231148, E=0.2387325362, G=0.2440993623
    D  ='Source 2027 Budget'!B8   <- as written in D8  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1290003.672
    F  =SUM(B8:D8)   <- as written in F8  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=2272537.757
[9] A="International freight & supply management"
    B  ='Source 2026 Budget'!B9   <- as written in B9  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=73690.03757
    C,E,G  =B9/B$42   <- as written in C9  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.01886423361, E=0.01790494022, G=0.01830745218
    D  ='Source 2027 Budget'!B9   <- as written in D9  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=96750.27538
    F  =SUM(B9:D9)   <- as written in F9  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=170440.3318
[10] A="Sub-total"
    B,D  =SUM(B8:B9)   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1056223.872, D=1386753.947
    C,E,G  =B10/B$42   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2703873484, E=0.2566374764, G=0.2624068145
    F  =SUM(B10:D10)   <- as written in F10  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=2442978.089
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities"
    B  ='Source 2026 Budget'!B13   <- as written in B13  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=14287.97219
    C,E,G  =B13/B$42   <- as written in C13  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.003657640218, E=0.003794306119, G=0.003736962864
    D  ='Source 2027 Budget'!B13   <- as written in D13  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=20502.73039
    F  =SUM(B13:D13)   <- as written in F13  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=34790.70623
[14] A="Supply management"
    B  ='Source 2026 Budget'!B14   <- as written in B14  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=30446.36339
    C,E,G  =B14/B$42   <- as written in C14  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.007794097147, E=0.01129229893, G=0.009824489213
    D  ='Source 2027 Budget'!B14   <- as written in D14  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=61018.52438
    F  =SUM(B14:D14)   <- as written in F14  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=91464.89557
[15] A="Sub-total"
    B,D  =SUM(B13:B14)   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=44734.33558, D=81521.25477
    C,E,G  =B15/B$42   <- as written in C15  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.01145173736, E=0.01508660505, G=0.01356145208
    F  =SUM(B15:D15)   <- as written in F15  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=126255.6018
[17] A="SMC delivery"
[18] A="Planning"
    B  ='Source 2026 Budget'!B18   <- as written in B18  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=34215.69598
    C,E,G  =B18/B$42   <- as written in C18  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.008759025008, E=0.00794722202, G=0.008287847392
    D  ='Source 2027 Budget'!B18   <- as written in D18  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=42943.22738
    F  =SUM(B18:D18)   <- as written in F18  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=77158.93211
[19] A="Community engagement"
    B  ='Source 2026 Budget'!B19   <- as written in B19  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=78231.23302
    C,E,G  =B19/B$42   <- as written in C19  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.020026754, E=0.0196383228, G=0.01980130681
    D  ='Source 2027 Budget'!B19   <- as written in D19  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=106116.6983
    F  =SUM(B19:D19)   <- as written in F19  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=184347.9513
[20] A="Training & implementation tools"
    B  ='Source 2026 Budget'!B20   <- as written in B20  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=235075.5958
    C,E,G  =B20/B$42   <- as written in C20  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.06017802542, E=0.05939630703, G=0.05972431472
    D  ='Source 2027 Budget'!B20   <- as written in D20  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=320951.0332
    F  =SUM(B20:D20)   <- as written in F20  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=556026.6891
[21] A="Administration of SMC medicines"
    B  ='Source 2026 Budget'!B21   <- as written in B21  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1278245.974
    C,E,G  =B21/B$42   <- as written in C21  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3272237531, E=0.2894724988, G=0.3053125835
    D  ='Source 2027 Budget'!B21   <- as written in D21  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1564179.698
    F  =SUM(B21:D21)   <- as written in F21  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=2842425.999
[22] A="Supervision"
    B  ='Source 2026 Budget'!B22   <- as written in B22  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=370552.6942
    C,E,G  =B22/B$42   <- as written in C22  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.09485939779, E=0.09138723732, G=0.09284413139
    D  ='Source 2027 Budget'!B22   <- as written in D22  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=493815.6883
    F  =SUM(B22:D22)   <- as written in F22  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=864368.4773
[23] A="M&E"
    B  ='Source 2026 Budget'!B23   <- as written in B23  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=282667.1213
    C,E,G  =B23/B$42   <- as written in C23  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.07236118727, E=0.06953241982, G=0.07071935018
    D  ='Source 2027 Budget'!B23   <- as written in D23  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=375722.0456
    F  =SUM(B23:D23)   <- as written in F23  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=658389.2392
[24] A="Sub-total"
    B,D  =SUM(B18:B23)   <- as written in B24  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2278988.314, D=2903728.39
    C,E,G  =B24/B$42   <- as written in C24  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.5834081426, E=0.5373740078, G=0.556689534
    F  =SUM(B24:D24)   <- as written in F24  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=5182717.288
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings"
    B  ='Source 2026 Budget'!B27   <- as written in B27  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=18727.75135
    C,E,G  =B27/B$42   <- as written in C27  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.004794198619, E=0.002498289331, G=0.003461630469
    D  ='Source 2027 Budget'!B27   <- as written in D27  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=13499.63629
    F  =SUM(B27:D27)   <- as written in F27  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=32227.39243
[28] A="Equipment & other operational costs"
    B  ='Source 2026 Budget'!B28   <- as written in B28  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=17062.54806
    C,E,G  =B28/B$42   <- as written in C28  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.004367915979, E=0.002176072974, G=0.003095748893
    D  ='Source 2027 Budget'!B28   <- as written in D28  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=11758.52346
    F  =SUM(B28:D28)   <- as written in F28  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=28821.07589
[29] A="Overheads"
    B  ='Source 2026 Budget'!B29   <- as written in B29  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=52711.71904
    C,E,G  =B29/B$42   <- as written in C29  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.01349390249, E=0.02705123361, G=0.02136271424
    D  ='Source 2027 Budget'!B29   <- as written in D29  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=146172.7473
    F  =SUM(B29:D29)   <- as written in F29  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=198884.4798
[30] A="Sub-total"
    B,D  =SUM(B27:B29)   <- as written in B30  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=88502.01845, D=171430.907
    C,E,G  =B30/B$42   <- as written in C30  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02265601709, E=0.03172559592, G=0.0279200936
    F  =SUM(B30:D30)   <- as written in F30  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=259932.9481
[32] A="Digitalisation"
[33] A="Staff & consultancies"
    B  ='Source 2026 Budget'!B33   <- as written in B33  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C,E,G  =B33/B$42   <- as written in C33  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0, E=0, G=0
    D  ='Source 2027 Budget'!B33   <- as written in D33  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=0
    F  =SUM(B33:D33)   <- as written in F33  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=0
[34] A="Other digitalisation costs"
    B  ='Source 2026 Budget'!B34   <- as written in B34  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=155000
    C,E,G  =B34/B$42   <- as written in C34  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.03967912496, E=0.03978864279, G=0.03974269446
    D  ='Source 2027 Budget'!B34   <- as written in D34  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=215000
    F  =SUM(B34:D34)   <- as written in F34  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=370000.0397
[35] A="Sub-total"
    B,D  =SUM(B33:B34)   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=155000, D=215000
    C,E,G  =B35/B$42   <- as written in C35  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.03967912496, E=0.03978864279, G=0.03974269446
    F  =SUM(B35:D35)   <- as written in F35  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=370000.0397
[37] A="External relations"
[38] A="Staff & consultancies"
    B  ='Source 2026 Budget'!B38   <- as written in B38  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C,E,G  =B38/B$42   <- as written in C38  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0, E=0, G=0
    D  ='Source 2027 Budget'!B38   <- as written in D38  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=0
    F  =SUM(B38:D38)   <- as written in F38  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=0
[39] A="Other external relations costs"
    B  ='Source 2026 Budget'!B39   <- as written in B39  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C,E,G  =B39/B$42   <- as written in C39  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0, E=0.001850634548, G=0.001074126762
    D  ='Source 2027 Budget'!B39   <- as written in D39  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=10000
    F  =SUM(B39:D39)   <- as written in F39  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=10000
[40] A="Sub-total"
    B,D  =SUM(B38:B39)   <- as written in B40  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0, D=10000
    C,E,G  =B40/B$42   <- as written in C40  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0, E=0.001850634548, G=0.001074126762
    F  =SUM(B40:D40)   <- as written in F40  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=10000
[42] A="TOTAL (excl. management fee)"
    B,D  =B30+B24+B15+B10+B5+B35+B40   <- as written in B42  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3906336.144, D=5403551.992
    F  =SUM(B42:D42)   <- as written in F42  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=9309888.136
    C,E  EMPTY (no value, no formula)
[44] A="Management fee"
    B,D  =B42*0.12   <- as written in B44  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=468760.3373, D=648426.2391
    F  =SUM(B44:D44)   <- as written in F44  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=1117186.576
    C,E  EMPTY (no value, no formula)
[46] A="TOTAL (incl. management fee)"
    B,D  =B42+B44   <- as written in B46  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4375096.481, D=6051978.231
    F  =SUM(B46:D46)   <- as written in F46  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=10427074.71
    C,E  EMPTY (no value, no formula)
[49] A="Added by GiveWell"
[50] A="Calculating additional costs (all countries)" | B="2026" | C="2027" | D="TOTAL" | E="Source"
[51] A="Malaria Consortium costs, excluding research and overheads" | E="We exclude overhead costs here in order to be comparable to estimates of government spending from ACCESS-SMC's costing analysis, which did not include research and overheads."
    B  =B46-B44-B29   <- as written in B51  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=3853624.425
    C  =D46-D44-D29   <- as written in C51  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=5257379.245
    D  =F46-F44-F29   <- as written in D51  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=9111003.656
[52] A="Funding from third-party funders for Malaria Consortium's philanthropically supported SMC program"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0
[53] A="Overheads" | E="See budget above"
    B  =B44+B29   <- as written in B53  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=521472.0563
    C  =D44+D29   <- as written in C53  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=794598.9863
    D  =F44+F29   <- as written in D53  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=1316071.056
[54] A="Estimate of government contributions (as a percentage of total recurrent costs)" | E="Percentage of total recurrent costs (excluding overheads) that were government contributions in 2015 and 2016, the years in which the ACCESS-SMC project commissioned a full costing analysis. We did not request estimates of government contributions from 2017 or 2018 or of "start-up costs" vs. "recurrent costs" for 2017 or 2018 as our understanding is that this data was not collected again in 2017 o…"
    B:D  entered values: B=0.1179251792, C=0.1179251792, D=0.1179251792  fmt 0.0%
[55] A="Estimate of government contributions" | E="Calculation. Assumes total recurrent costs include Malaria Consortium, government, and third-party funding for non-research expenses."
    B:D  =(B51+B52)/(1-B54)-(B51+B52)   <- as written in B55  fmt "$"#,##0
        values: B=515193.655, C=702862.5861, D=1218056.239
[56] A="Total cost, including overheads, research, third-party funding, and government contributions" | E="Calculation."
    B:D  =sum(B51,B52,B53,B55)   <- as written in B56  fmt "$"#,##0
        values: B=4890290.136, C=6754840.817, D=11645130.95
```
