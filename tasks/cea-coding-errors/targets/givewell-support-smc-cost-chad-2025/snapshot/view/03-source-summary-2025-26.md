# Source Summary 2025-26

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Chad budget 2025-26"
[2] A="Budget item" | D="TOTAL" | E="% of total (Added by GiveWell)"
    B:C  entered values: B=2025, C=2026
[3] A="Malaria Consortium staff"
[4] A="Staff & consultants"
    B  ='Source 2025 Budget'!B4   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=340999.9136
    C  ='Source 2026 Budget'!B4   <- as written in C4  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=340999.9136
    D  =SUM(B4:C4)   <- as written in D4  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=681999.8272
[5] A="Sub-total"
    B:C  =B4   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=340999.9136, C=340999.9136
    D  =SUM(B5:C5)   <- as written in D5  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=681999.8272
    E  =D5/$D$51   <- as written in E5  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.2030273208
[7] A="Medicines & freight"
[8] A="Medicines"
    B  ='Source 2025 Budget'!B8   <- as written in B8  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=316100
    C  ='Source 2026 Budget'!B8   <- as written in C8  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=327479.6
    D  =SUM(B8:C8)   <- as written in D8  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=643579.6
[9] A="International freight & supply management"
    B  ='Source 2025 Budget'!B9   <- as written in B9  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=23707.5
    C  ='Source 2026 Budget'!B9   <- as written in C9  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=24560.97
    D  =SUM(B9:C9)   <- as written in D9  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=48268.47
[10] A="Sub-total"
    B:C  =SUM(B8:B9)   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=339807.5, C=352040.57
    D  =SUM(B10:C10)   <- as written in D10  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=691848.07
    E  =D10/$D$51   <- as written in E10  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.2059590846
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities"
    B  ='Source 2025 Budget'!B13   <- as written in B13  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4609.622046
    C  ='Source 2026 Budget'!B13   <- as written in C13  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4695.322225
    D  =SUM(B13:C13)   <- as written in D13  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=9304.944271
[14] A="Supply management"
    B  ='Source 2025 Budget'!B14   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=26342.47629
    C  ='Source 2026 Budget'!B14   <- as written in C14  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=30572.16098
    D  =SUM(B14:C14)   <- as written in D14  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=56914.63727
[15] A="Sub-total"
    B:C  =SUM(B13:B14)   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=30952.09833, C=35267.48321
    D  =SUM(B15:C15)   <- as written in D15  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=66219.58154
    E  =D15/$D$51   <- as written in E15  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.01971317835
[17] A="SMC delivery"
[18] A="Planning"
    B  ='Source 2025 Budget'!B18   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7727.63394
    C  ='Source 2026 Budget'!B18   <- as written in C18  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=8727.531402
    D  =SUM(B18:C18)   <- as written in D18  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=16455.16534
[19] A="Community engagement"
    B  ='Source 2025 Budget'!B19   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=27284.85004
    C  ='Source 2026 Budget'!B19   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=27491.25865
    D  =SUM(B19:C19)   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=54776.10869
[20] A="Training & implementation tools"
    B  ='Source 2025 Budget'!B20   <- as written in B20  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=79121.88052
    C  ='Source 2026 Budget'!B20   <- as written in C20  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=80409.73956
    D  =SUM(B20:C20)   <- as written in D20  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=159531.6201
[21] A="Administration of SMC medicines"
    B  ='Source 2025 Budget'!B21   <- as written in B21  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=231102.9336
    C  ='Source 2026 Budget'!B21   <- as written in C21  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=237329.5709
    D  =SUM(B21:C21)   <- as written in D21  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=468432.5045
[22] A="Supervision"
    B  ='Source 2025 Budget'!B22   <- as written in B22  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=122321.4663
    C  ='Source 2026 Budget'!B22   <- as written in C22  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=123262.9941
    D  =SUM(B22:C22)   <- as written in D22  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=245584.4604
[23] A="M&E"
    B  ='Source 2025 Budget'!B23   <- as written in B23  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=88466.56242
    C  ='Source 2026 Budget'!B23   <- as written in C23  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=93054.92438
    D  =SUM(B23:C23)   <- as written in D23  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=181521.4868
[24] A="Sub-total"
    B:C  =SUM(B18:B23)   <- as written in B24  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=556025.3268, C=570276.019
    D  =SUM(B24:C24)   <- as written in D24  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=1126301.346
    E  =D24/$D$51   <- as written in E24  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.335293259
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings"
    B  ='Source 2025 Budget'!B27   <- as written in B27  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2030.248654
    C  ='Source 2026 Budget'!B27   <- as written in C27  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2030.248654
    D  =SUM(B27:C27)   <- as written in D27  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4060.497308
[28] A="Equipment & other operational costs"
    B  ='Source 2025 Budget'!B28   <- as written in B28  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  ='Source 2026 Budget'!B28   <- as written in C28  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D  =SUM(B28:C28)   <- as written in D28  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0
[29] A="Overheads"
    B  ='Source 2025 Budget'!B29   <- as written in B29  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=105353.3705
    C  ='Source 2026 Budget'!B29   <- as written in C29  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=93461.02825
    D  =SUM(B29:C29)   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=198814.3987
[30] A="Sub-total"
    B:C  =SUM(B27:B29)   <- as written in B30  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=107383.6191, C=95491.2769
    D  =SUM(B30:C30)   <- as written in D30  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=202874.896
    E  =D30/$D$51   <- as written in E30  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.06039465842
[32] A="Digitalisation"
[33] A="Staff & consultancies"
    B  ='Source 2025 Budget'!B33   <- as written in B33  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  ='Source 2026 Budget'!B33   <- as written in C33  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D  =SUM(B33:C33)   <- as written in D33  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0
[34] A="Other digitalisation costs"
    B  ='Source 2025 Budget'!B34   <- as written in B34  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=70000
    C  ='Source 2026 Budget'!B34   <- as written in C34  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=50000
    D  =SUM(B34:C34)   <- as written in D34  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=120000
[35] A="Sub-total"
    B:C  =SUM(B33:B34)   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=70000, C=50000
    D  =SUM(B35:C35)   <- as written in D35  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=120000
    E  =D35/$D$51   <- as written in E35  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.03572329131
[37] A="Research"
[38] A="Staff & consultancies"
    B  ='Source 2025 Budget'!B38   <- as written in B38  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=15000
    C  ='Source 2026 Budget'!B38   <- as written in C38  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=15000
    D  =SUM(B38:C38)   <- as written in D38  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=30000
[39] A="Other research costs"
    B  ='Source 2025 Budget'!B39   <- as written in B39  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=30000
    C  ='Source 2026 Budget'!B39   <- as written in C39  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=30000
    D  =SUM(B39:C39)   <- as written in D39  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=60000
[40] A="Sub-total"
    B:C  =SUM(B38:B39)   <- as written in B40  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=45000, C=45000
    D  =SUM(B40:C40)   <- as written in D40  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=90000
    E  =D40/$D$51   <- as written in E40  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.02679246848
[42] A="External relations"
[43] A="Staff & consultancies"
    B  ='Source 2025 Budget'!B43   <- as written in B43  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  ='Source 2026 Budget'!B43   <- as written in C43  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D  =SUM(B43:C43)   <- as written in D43  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0
[44] A="Other external relations costs"
    B  ='Source 2025 Budget'!B44   <- as written in B44  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10000
    C  ='Source 2026 Budget'!B44   <- as written in C44  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=10000
    D  =SUM(B44:C44)   <- as written in D44  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=20000
[45] A="Sub-total"
    B:C  =SUM(B43:B44)   <- as written in B45  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10000, C=10000
    D  =SUM(B45:C45)   <- as written in D45  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=20000
    E  =D45/$D$51   <- as written in E45  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.005953881885
[47] A="TOTAL (excl. management fee)"
    B:C  =B30+B24+B15+B10+B5+B35+B40+B45   <- as written in B47  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1500168.458, C=1499075.263
    D  =SUM(B47:C47)   <- as written in D47  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2999243.721
[49] A="Management fee"
    B:C  =B47*0.12   <- as written in B49  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=180020.2149, C=179889.0315
    D  =SUM(B49:C49)   <- as written in D49  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=359909.2465
    E  =D49/$D$51   <- as written in E49  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.1071428571
[51] A="TOTAL (incl. management fee)"
    B:C  =B47+B49   <- as written in B51  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1680188.673, C=1678964.294
    D  =SUM(B51:C51)   <- as written in D51  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=3359152.967
[54] A="Added by GiveWell"
[55] A="Calculating additional costs (all countries)" | D="TOTAL" | E="Source"
    B:C  entered values: B=2025, C=2026
[56] A="Malaria Consortium costs, excluding research and overheads" | E="We exclude research and overhead costs here in order to be comparable to estimates of government spending from ACCESS-SMC's costing analysis, which did not include research and overheads."
    B:D  =B51-B49-B29-B40   <- as written in B56  fmt "$"#,##0
        values: B=1349815.087, C=1360614.234, D=2710429.322
[57] A="Funding from third-party funders for Malaria Consortium's philanthropically supported SMC program"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0
[58] A="Research (including third-party funding)" | E="See budget above"
    B:D  =B40   <- as written in B58  fmt "$"#,##0
        values: B=45000, C=45000, D=90000
[59] A="Overheads" | E="See budget above"
    B:D  =B29+B49   <- as written in B59  fmt "$"#,##0
        values: B=285373.5854, C=273350.0598, D=558723.6452
[60] A="Estimate of government contributions (as a percentage of total recurrent costs)" | E="Percentage of total recurrent costs (excluding research and overheads) that were government contributions in 2015 and 2016, the years in which the ACCESS-SMC project commissioned a full costing analysis. We did not request estimates of government contributions from 2017 or 2018 or of "start-up costs" vs. "recurrent costs" for 2017 or 2018 as our understanding is that this data was not collected ag…"
    B:D  entered values: B=0.1179251792, C=0.1179251792, D=0.1179251792  fmt 0.0%
[61] A="Estimate of government contributions" | E="Calculation. Assumes total recurrent costs include Malaria Consortium, government, and third-party funding for non-research expenses."
    B:D  =(B56+B57)/(1-B60)-(B56+B57)   <- as written in B61  fmt "$"#,##0
        values: B=180457.6917, C=181901.437, D=362359.1287
[62] A="Total cost, including overheads, research, third-party funding, and government contributions" | E="Calculation."
    B:D  =sum(B56,B57,B58,B59,B61)   <- as written in B62  fmt "$"#,##0
        values: B=1860646.365, C=1860865.731, D=3721512.096
```
