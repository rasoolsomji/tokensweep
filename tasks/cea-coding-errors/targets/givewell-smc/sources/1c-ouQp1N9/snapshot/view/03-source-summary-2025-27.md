# Source Summary 2025-27

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Côte d'Ivoire SMC budget proposal for 2025-2027"
[2] A="Budget item" | E="TOTAL"
    B:D  entered values: B=2025, C=2026, D=2027
[3] A="Staff"
[4] A="Staff & consultancies"
    B  ='Source 2025 budget'!B4   <- as written in B4  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=215529.47
    C  ='Source 2026 budget'!B4   <- as written in C4  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=226305.9435
    D  ='Source 2027 budget'!B4   <- as written in D4  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=237621.2407
    E  =SUM(B4:D4)   <- as written in E4  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=679456.6542
[5] A="Sub-total"
    B:E  =B4   <- as written in B5  fmt #,##0
        values: B=215529.47, C=226305.9435, D=237621.2407, E=679456.6542
[7] A="Medicines & freight"
[8] A="Medicines"
    B  ='Source 2025 budget'!B8   <- as written in B8  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  ='Source 2026 budget'!B8   <- as written in C8  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=289695.4914
    D  ='Source 2027 budget'!B8   <- as written in D8  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=298095.7149
    E  =SUM(B8:D8)   <- as written in E8  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=587791.2062
[9] A="International freight & supply management"
    B  ='Source 2025 budget'!B9   <- as written in B9  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  ='Source 2026 budget'!B9   <- as written in C9  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=23488.82362
    D  ='Source 2027 budget'!B9   <- as written in D9  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=24169.92283
    E  =SUM(B9:D9)   <- as written in E9  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=47658.74645
[10] A="Sub-total"
    B:E  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=0, C=313184.315, D=322265.6377, E=635449.9527
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities"
    B  ='Source 2025 budget'!B13   <- as written in B13  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=21002.19136
    C  ='Source 2026 budget'!B13   <- as written in C13  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=21002.19136
    D  ='Source 2027 budget'!B13   <- as written in D13  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=21422.23519
    E  =SUM(B13:D13)   <- as written in E13  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=63426.6179
[14] A="Supply management"
    B  ='Source 2025 budget'!B14   <- as written in B14  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=5000
    C  ='Source 2026 budget'!B14   <- as written in C14  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=5000
    D  ='Source 2027 budget'!B14   <- as written in D14  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=5000
    E  =SUM(B14:D14)   <- as written in E14  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=15000
[15] A="Sub-total"
    B:E  =SUM(B13:B14)   <- as written in B15  fmt #,##0
        values: B=26002.19136, C=26002.19136, D=26422.23519, E=78426.6179
[17] A="SMC delivery"
[18] A="Planning"
    B  ='Source 2025 budget'!B18   <- as written in B18  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=13177.16049
    C  ='Source 2026 budget'!B18   <- as written in C18  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=13177.16049
    D  ='Source 2027 budget'!B18   <- as written in D18  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=13177.16049
    E  =SUM(B18:D18)   <- as written in E18  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=39531.48148
[19] A="Community engagement"
    B  ='Source 2025 budget'!B19   <- as written in B19  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=42613.88889
    C  ='Source 2026 budget'!B19   <- as written in C19  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=50517.36111
    D  ='Source 2027 budget'!B19   <- as written in D19  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=51527.70833
    E  =SUM(B19:D19)   <- as written in E19  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=144658.9583
[20] A="Training & implementation tools"
    B  ='Source 2025 budget'!B20   <- as written in B20  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=62602.78949
    C  ='Source 2026 budget'!B20   <- as written in C20  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=47734.88825
    D  ='Source 2027 budget'!B20   <- as written in D20  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=40660.91935
    E  =SUM(B20:D20)   <- as written in E20  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=150998.5971
[21] A="Administration of SMC medicines"
    B  ='Source 2025 budget'!B21   <- as written in B21  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=222762.963
    C  ='Source 2026 budget'!B21   <- as written in C21  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=278453.7037
    D  ='Source 2027 budget'!B21   <- as written in D21  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=284022.7778
    E  =SUM(B21:D21)   <- as written in E21  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=785239.4444
[22] A="Supervision"
    B  ='Source 2025 budget'!B22   <- as written in B22  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=26336.41975
    C  ='Source 2026 budget'!B22   <- as written in C22  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=32920.52469
    D  ='Source 2027 budget'!B22   <- as written in D22  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=33578.93519
    E  =SUM(B22:D22)   <- as written in E22  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=92835.87963
[23] A="M&E"
    B  ='Source 2025 budget'!B23   <- as written in B23  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=71384.87654
    C  ='Source 2026 budget'!B23   <- as written in C23  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=59158.25617
    D  ='Source 2027 budget'!B23   <- as written in D23  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=60085.59414
    E  =SUM(B23:D23)   <- as written in E23  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=190628.7269
[24] A="Sub-total"
    B:E  =SUM(B18:B23)   <- as written in B24  fmt #,##0
        values: B=438878.0981, C=481961.8944, D=483053.0953, E=1403893.088
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings"
    B  ='Source 2025 budget'!B27   <- as written in B27  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=41744
    C  ='Source 2026 budget'!B27   <- as written in C27  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=44944
    D  ='Source 2027 budget'!B27   <- as written in D27  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=42944
    E  =SUM(B27:D27)   <- as written in E27  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=129632
[28] A="Equipment"
    B  ='Source 2025 budget'!B29   <- as written in B28  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=174168.6911
    C  ='Source 2026 budget'!B28   <- as written in C28  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=6420
    D  ='Source 2027 budget'!B28   <- as written in D28  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=6420
    E  =SUM(B28:D28)   <- as written in E28  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=187008.6911
[29] A="Overheads"
    B  ='Source 2025 budget'!B28   <- as written in B29  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=96452
    C  ='Source 2026 budget'!B29   <- as written in C29  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=207794.2013
    D  ='Source 2027 budget'!B29   <- as written in D29  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=210183.1451
    E  =SUM(B29:D29)   <- as written in E29  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=514429.3464
[30] A="Sub-total"
    B:E  =SUM(B27:B29)   <- as written in B30  fmt #,##0
        values: B=312364.6911, C=259158.2013, D=259547.1451, E=831070.0375
[32] A="TOTAL"
    B  =(B30+B24+B15+B10+B5)   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=992774.4506
    C:E  =C30+C24+C15+C10+C5   <- as written in C32  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1306612.546, D=1328909.354, E=3628296.35
[33] A="[added by GiveWell] Markup for excluded cost categories: Digital, Research, External relations, Above-country"
    B:D  entered values: B=0.15, C=0.15, D=0.15  fmt 0%
[34] A="[added by GiveWell] TOTAL (including markup for excluded costs)"
    B:D  =B32*(1+B33)   <- as written in B34  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1141690.618, C=1502604.427, D=1528245.757
    E  =sum(B34:D34)   <- as written in E34  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=4172540.803
[35] A="[edited by GiveWell] Management fee (12%)"
    B:E  =B34*0.12   <- as written in B35  fmt #,##0
        values: B=137002.8742, C=180312.5313, D=183389.4908, E=500704.8963
[36] A="[added by GiveWell] TOTAL (including Management fee)"
    B:D  =sum(B34:B35)   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1278693.492, C=1682916.959, D=1711635.248
    E  =sum(B36:D36)   <- as written in E36  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=4673245.699
[39] A="Added by GiveWell"
[40] A="Calculating additional costs (all countries)" | E="TOTAL" | F="Source"
    B:D  entered values: B=2025, C=2026, D=2027
[41] A="Malaria Consortium costs, excluding research and overheads" | F="We exclude research and overhead costs here in order to be comparable to estimates of government spending from ACCESS-SMC's costing analysis, which did not include research and overheads."
    B:E  =B36-B35-B29   <- as written in B41  fmt "$"#,##0
        values: B=1045238.618, C=1294810.226, D=1318062.612, E=3658111.456
[42] A="Funding from third-party funders for Malaria Consortium's philanthropically supported SMC program" | F="SPAQ for 2025 will be procured by the Global Fund. We back-calculate Global Fund SMC medicines costs for 2025 based on the difference between costs for 2026 and 2027"
    B  =(C10/D10)*C10   <- as written in B42  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=304358.9005
    C:D  entered values: C=0, D=0  fmt "$"#,##0
    E  =(C10/D10)*C10   <- as written in E42  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=304358.9005
[43] A="Research (including third-party funding)" | F="See budget above."
    B:E  entered values: B=0, C=0, D=0, E=0  fmt "$"#,##0
[44] A="Overheads" | F="See budget above."
    B:E  =B29+B35   <- as written in B44  fmt "$"#,##0
        values: B=233454.8742, C=388106.7326, D=393572.6359, E=1015134.243
[45] A="Estimate of government contributions (as a percentage of total recurrent costs)" | F="Percentage of total recurrent costs (excluding research and overheads) that were government contributions in 2015 and 2016, the years in which the ACCESS-SMC project commissioned a full costing analysis. We did not request estimates of government contributions from 2017 or 2018 or of "start-up costs" vs. "recurrent costs" for 2017 or 2018 as our understanding is that this data was not collected ag…"
    B:E  entered values: B=0.1179251792, C=0.1179251792, D=0.1179251792, E=0.1179251792  fmt 0.0%
[46] A="Estimate of government contributions" | F="Calculation. Assumes total recurrent costs include Malaria Consortium, government, and third-party funding for non-research expenses."
    B:E  =(B41+B42)/(1-B45)-(B41+B42)   <- as written in B46  fmt "$"#,##0
        values: B=180428.6048, C=173104.0546, D=176212.6818, E=529745.3412
[47] A="Total cost, including overheads, research, third-party funding, and government contributions" | F="Calculation."
    B:E  =sum(B41,B42,B43,B44,B46)   <- as written in B47  fmt "$"#,##0
        values: B=1763480.998, C=1856021.013, D=1887847.93, E=5507349.941
```
