# Source Summary 2025-27

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Mozambique 2025/26-2026/27 Detailed Budget"
[2] A="Budget item" | B="2025/26" | C="2026/27" | D="TOTAL" | E="(added by GiveWell) % of total"
[3] A="Malaria Consortium staff"
[4] A="Staff & consultants"
    B  ='Source 2025_26 Budget'!B4   <- as written in B4  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1282886.702
    C  ='Source 2026_27 Budget'!B4   <- as written in C4  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=1336067.327
    D  =SUM(B4:C4)   <- as written in D4  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=2618954.03
    E  =D4/$D$52   <- as written in E4  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1570784272
[5] A="Sub-total"
    B:C  =B4   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1282886.702, C=1336067.327
    D  =SUM(B5:C5)   <- as written in D5  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=2618954.03
    E  =D5/$D$52   <- as written in E5  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.1570784272
[7] A="Medicines & freight"
[8] A="Medicines"
    B  ='Source 2025_26 Budget'!B8   <- as written in B8  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1896793.531
    C  ='Source 2026_27 Budget'!B8   <- as written in C8  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=1961285
    D  =SUM(B8:C8)   <- as written in D8  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=3858078.531
    E  =D8/$D$52   <- as written in E8  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2313980699
[9] A="International freight & supply management"
    B  ='Source 2025_26 Budget'!B9   <- as written in B9  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=142259.5148
    C  ='Source 2026_27 Budget'!B9   <- as written in C9  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=147096
    D  =SUM(B9:C9)   <- as written in D9  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=289355.5148
    E  =D9/$D$52   <- as written in E9  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.01735483275
[10] A="Sub-total"
    B:C  =SUM(B8:B9)   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2039053.046, C=2108381
    D  =SUM(B10:C10)   <- as written in D10  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=4147434.046
    E  =D10/$D$52   <- as written in E10  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.2487529027
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities"
    B  ='Source 2025_26 Budget'!B13   <- as written in B13  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=80752.56917
    C  ='Source 2026_27 Budget'!B13   <- as written in C13  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=78023.71542
    D  =SUM(B13:C13)   <- as written in D13  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=158776.2846
    E  =D13/$D$52   <- as written in E13  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.009523011393
[14] A="Supply management"
    B  ='Source 2025_26 Budget'!B14   <- as written in B14  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=203889.9605
    C  ='Source 2026_27 Budget'!B14   <- as written in C14  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=185866.2451
    D  =SUM(B14:C14)   <- as written in D14  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=389756.2055
    E  =D14/$D$52   <- as written in E14  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.02337661947
[15] A="Sub-total"
    B:C  =SUM(B13:B14)   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=284642.5296, C=263889.9605
    D  =SUM(B15:C15)   <- as written in D15  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=548532.4901
    E  =D15/$D$52   <- as written in E15  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.03289963086
[17] A="SMC delivery"
[18] A="Planning"
    B  ='Source 2025_26 Budget'!B18   <- as written in B18  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=19791.30435
    C  ='Source 2026_27 Budget'!B18   <- as written in C18  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=19728.06324
    D  =SUM(B18:C18)   <- as written in D18  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=39519.36759
    E  =D18/$D$52   <- as written in E18  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.002370274558
[19] A="Community engagement"
    B  ='Source 2025_26 Budget'!B19   <- as written in B19  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=261223.7154
    C  ='Source 2026_27 Budget'!B19   <- as written in C19  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=271320.1581
    D  =SUM(B19:C19)   <- as written in D19  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=532543.8735
    E  =D19/$D$52   <- as written in E19  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.03194067293
[20] A="Training & implementation tools"
    B  ='Source 2025_26 Budget'!B20   <- as written in B20  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=677163.1462
    C  ='Source 2026_27 Budget'!B20   <- as written in C20  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=698238.8933
    D  =SUM(B20:C20)   <- as written in D20  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1375402.04
    E  =D20/$D$52   <- as written in E20  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.08249323459
[21] A="Administration of SMC medicines"
    B  ='Source 2025_26 Budget'!B21   <- as written in B21  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1168243.099
    C  ='Source 2026_27 Budget'!B21   <- as written in C21  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=1291354.561
    D  =SUM(B21:C21)   <- as written in D21  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=2459597.66
    E  =D21/$D$52   <- as written in E21  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1475206237
[22] A="Supervision"
    B  ='Source 2025_26 Budget'!B22   <- as written in B22  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=528699.6996
    C  ='Source 2026_27 Budget'!B22   <- as written in C22  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=508496.6957
    D  =SUM(B22:C22)   <- as written in D22  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1037196.395
    E  =D22/$D$52   <- as written in E22  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.06220849111
[23] A="M&E"
    B  ='Source 2025_26 Budget'!B23   <- as written in B23  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=261950.9881
    C  ='Source 2026_27 Budget'!B23   <- as written in C23  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=252014.2292
    D  =SUM(B23:C23)   <- as written in D23  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=513965.2174
    E  =D23/$D$52   <- as written in E23  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.03082637079
[24] A="Sub-total"
    B:C  =SUM(B18:B23)   <- as written in B24  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2917071.953, C=3041152.601
    D  =SUM(B24:C24)   <- as written in D24  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=5958224.553
    E  =D24/$D$52   <- as written in E24  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.3573596677
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings"
    B  ='Source 2025_26 Budget'!B27   <- as written in B27  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=27630
    C  ='Source 2026_27 Budget'!B27   <- as written in C27  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=27630
    D  =SUM(B27:C27)   <- as written in D27  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=55260
    E  =D27/$D$52   <- as written in E27  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.003314359011
[28] A="Equipment & other operational costs"
    B  ='Source 2025_26 Budget'!B28   <- as written in B28  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=15000
    C  ='Source 2026_27 Budget'!B28   <- as written in C28  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=0
    D  =SUM(B28:C28)   <- as written in D28  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=15000
    E  =D28/$D$52   <- as written in E28  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.0008996631409
[29] A="Overheads"
    B  ='Source 2025_26 Budget'!B29   <- as written in B29  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=148669.9407
    C  ='Source 2026_27 Budget'!B29   <- as written in C29  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=145669.9407
    D  =SUM(B29:C29)   <- as written in D29  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=294339.8814
    E  =D29/$D$52   <- as written in E29  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.01765378281
[30] A="Sub-total"
    B:C  =SUM(B27:B29)   <- as written in B30  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=191299.9407, C=173299.9407
    D  =SUM(B30:C30)   <- as written in D30  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=364599.8814
    E  =D30/$D$52   <- as written in E30  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.02186780497
[32] A="Digitalisation"
[33] A="Staff & consultancies"
    B  ='Source 2025_26 Budget'!B33   <- as written in B33  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=130077.69
    C  ='Source 2026_27 Budget'!B33   <- as written in C33  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=135571.75
    D  =SUM(B33:C33)   <- as written in D33  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=265649.44
    E  =D33/$D$52   <- as written in E33  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.01593300064
[34] A="Other digitalisation costs"
    B  ='Source 2025_26 Budget'!B34   <- as written in B34  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=323412.4901
    C  ='Source 2026_27 Budget'!B34   <- as written in C34  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=273360.3162
    D  =SUM(B34:C34)   <- as written in D34  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=596772.8063
    E  =D34/$D$52   <- as written in E34  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.03579296649
[35] A="Sub-total"
    B:C  =SUM(B33:B34)   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=453490.1801, C=408932.0662
    D  =SUM(B35:C35)   <- as written in D35  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=862422.2463
    E  =D35/$D$52   <- as written in E35  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.05172596713
[37] A="Research"
[38] A="Staff & consultancies"
    B  ='Source 2025_26 Budget'!B38   <- as written in B38  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=10000
    C  ='Source 2026_27 Budget'!B38   <- as written in C38  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=10000
    D  =SUM(B38:C38)   <- as written in D38  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=20000
    E  =D38/$D$52   <- as written in E38  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.001199550855
[39] A="Other research costs"
    B  ='Source 2025_26 Budget'!B39   <- as written in B39  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=40000
    C  ='Source 2026_27 Budget'!B39   <- as written in C39  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=40000
    D  =SUM(B39:C39)   <- as written in D39  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=80000
    E  =D39/$D$52   <- as written in E39  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.004798203418
[40] A="Sub-total"
    B:C  =SUM(B38:B39)   <- as written in B40  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=50000, C=50000
    D  =SUM(B40:C40)   <- as written in D40  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=100000
    E  =D40/$D$52   <- as written in E40  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.005997754273
[42] A="External relations"
[43] A="Staff & consultancies"
    B  ='Source 2025_26 Budget'!B43   <- as written in B43  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  ='Source 2026_27 Budget'!B43   <- as written in C43  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=0
    D  =SUM(B43:C43)   <- as written in D43  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=0
    E  =D43/$D$52   <- as written in E43  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0
[44] A="Other external relations costs"
    B  ='Source 2025_26 Budget'!B44   <- as written in B44  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=23136.75889
    C  ='Source 2026_27 Budget'!B44   <- as written in C44  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=24559.68379
    D  =SUM(B44:C44)   <- as written in D44  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=47696.44269
    E  =D44/$D$52   <- as written in E44  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.002860715429
[45] A="Sub-total"
    B:C  =SUM(B43:B44)   <- as written in B45  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=23136.75889, C=24559.68379
    D  =SUM(B45:C45)   <- as written in D45  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=47696.44269
    E  =D45/$D$52   <- as written in E45  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.002860715429
[47] A="(added by GiveWell) Above-country costs" [note]
    B:D  =0.0175*sum(B5,B10,B15,B24,B30)   <- as written in B47  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=117511.698, C=121148.8395, D=238660.5375
    E  =D47/$D$52   <- as written in E47  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.01431427259
[48] A="TOTAL (excl. management fee)" [note]
    B:D  =B30+B24+B15+B10+B5+B35+B40+B45+B47   <- as written in B48  fmt #,##0
        values: B=7359092.808, C=7527431.419, D=14886524.23
[50] A="Management fee" [note]
    B:C  =B48*0.12   <- as written in B50  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=883091.137, C=903291.7703
    D  =SUM(B50:C50)   <- as written in D50  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=1786382.907
    E  =D50/$D$52   <- as written in E50  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.1071428571
[52] A="TOTAL (incl. management fee)" [note]
    B:C  =B48+B50   <- as written in B52  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8242183.945, C=8430723.189
    D  =SUM(B52:C52)   <- as written in D52  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=16672907.13
[54] A="Costs from cancelled '24-'25 campaign expected to be incurred in first half of 2025, plus management fee" [note]
    B:D  entered values: B=392000, C=392000, D=784000  fmt "$"#,##0
[55] A="Adjusted total (incl. management fee)"
    B:D  =B52+B54   <- as written in B55  fmt #,##0
        values: B=8634183.945, C=8822723.189, D=17456907.13
[57] A="Added by GiveWell"
[58] A="Calculating additional costs (all countries)" | D="TOTAL" | E="Source"
    B:C  entered values: B=2025, C=2026
[59] A="Malaria Consortium costs, excluding research and overheads" | E="We exclude research and overhead costs here in order to be comparable to estimates of government spending from ACCESS-SMC's costing analysis, which did not include research and overheads."
    B:D  =B52-B50-B40-B29   <- as written in B59  fmt "$"#,##0
        values: B=7160422.867, C=7331761.478, D=14492184.35
[60] A="Funding from third-party funders for Malaria Consortium's philanthropically supported SMC program" | E="Based on coversations with Malaria Consortium, our understanding is that there will be no philanthropic funding from third-parties for their SMC program in Mozambique"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0
[61] A="Research (including third-party funding)" | E="See budget above"
    B:D  =B40   <- as written in B61  fmt "$"#,##0
        values: B=50000, C=50000, D=100000
[62] A="Overheads" | E="See budget above"
    B:D  =B29+B50   <- as written in B62  fmt "$"#,##0
        values: B=1031761.078, C=1048961.711, D=2080722.789
[63] A="Estimate of government contributions (as a percentage of total recurrent costs)" | E="Percentage of total recurrent costs (excluding research and overheads) that were government contributions in 2015 and 2016, the years in which the ACCESS-SMC project commissioned a full costing analysis. We did not request estimates of government contributions from 2017 or 2018 or of "start-up costs" vs. "recurrent costs" for 2017 or 2018 as our understanding is that this data was not collected ag…"
    B:D  entered values: B=0.1179251792, C=0.1179251792, D=0.1179251792  fmt 0.0%
[64] A="Estimate of government contributions" | E="Calculation. Assumes total recurrent costs include Malaria Consortium, government, and third-party funding for non-research expenses."
    B:D  =(B59+B60)/(1-B63)-(B59+B60)   <- as written in B64  fmt "$"#,##0
        values: B=957281.7747, C=980188.1494, D=1937469.924
[65] A="Total cost, including overheads, research, third-party funding, and government contributions" | E="Calculation."
    B:D  =sum(B59,B60,B61,B62,B64)   <- as written in B65  fmt "$"#,##0
        values: B=9199465.72, C=9410911.339, D=18610377.06
```
