# Source South Sudan Summary 2023

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, South Sudan 2025 SMC budget"
[2] A="Budget item" | E="[added by GiveWell] % of total for 2025"
    B:D  entered values: B=2023, C=2024, D=2025
[3] A="Staff"
[4] A="Staff & consultants"
    B:C  entered values: B=457566.64, C=482639.3796  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B4   <- as written in D4  fmt #,##0
        values: D=486801
[5] A="Sub-total"
    B:D  =B4   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=457566.64, C=482639.3796, D=486801
    E  =D5/$D$41   <- as written in E5  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.4476981813
[7] A="Medicines & freight"
[8] A="Medicines"
    B:D  entered values: B=110298.58, C=168132, D=0  fmt #,##0
[9] A="International freight & supply management"
    B:D  entered values: B=65925.06, C=17238.14, D=0  fmt #,##0
[10] A="Sub-total"
    B:D  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=176223.64, C=185370.14, D=0
[12] A="Other commodities"
[13] A="COVID-19 commodities"
    B:C  entered values: B=717.33, C=900  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B13   <- as written in D13  fmt #,##0
        values: D=0
[14] A="Other SMC commodities"
    B:C  entered values: B=20611.25, C=10897.5  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B14   <- as written in D14  fmt #,##0
        values: D=7629
[15] A="Supply management"
    B:C  entered values: B=8415.62, C=11400  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B15   <- as written in D15  fmt #,##0
        values: D=6000
[16] A="Sub-total"
    B:D  =SUM(B13:B15)   <- as written in B16  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=29744.2, C=23197.5, D=13629
    E  =D16/$D$41   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.01253423578
[18] A="Intervention delivery"
[19] A="Planning"
    B:C  entered values: B=6935.14, C=0  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B19   <- as written in D19  fmt #,##0
        values: D=0
[20] A="Community engagement"
    B:C  entered values: B=3578.73, C=23230.05  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B20   <- as written in D20  fmt #,##0
        values: D=24792
[21] A="Training & implementation tools"
    B:C  entered values: B=33978, C=25172.52657  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B21   <- as written in D21  fmt #,##0
        values: D=25139
[22] A="Administration of SMC medicines"
    B:C  entered values: B=32271.03, C=91238.77  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B22   <- as written in D22  fmt #,##0
        values: D=89625
[23] A="Supervision"
    B:C  entered values: B=7413.23, C=7465.93  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B23   <- as written in D23  fmt #,##0
        values: D=8610
[24] A="M&E"
    B:C  entered values: B=19270.25, C=59551.5  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B24   <- as written in D24  fmt #,##0
        values: D=58175
[25] A="Sub-total"
    B:D  =SUM(B19:B24)   <- as written in B25  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=103446.38, C=206658.7766, D=206341
    E  =D25/$D$41   <- as written in E25  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1897664352
[27] A="Malaria Consortium operational costs"
[28] A="Travel & meetings"
    B:C  entered values: B=10287.53, C=10070.2  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B28   <- as written in D28  fmt #,##0
        values: D=4290
[29] A="Equipment"
    B:C  entered values: B=0, C=0  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B29   <- as written in D29  fmt #,##0
        values: D=0
[30] A="Overheads"
    B:C  entered values: B=230174.47, C=229145.81  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B30   <- as written in D30  fmt #,##0
        values: D=199780
[31] A="Sub-total"
    B:D  =SUM(B28:B30)   <- as written in B31  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=240462, C=239216.01, D=204070
    E  =D31/$D$41   <- as written in E31  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1876778557
[33] A="[added by GiveWell] Digital" [note]
    B  ='Source 2023 Malaria Consortium '!F40   <- as written in B33  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  =B33   <- as written in C33  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=0
    D  ='Source 2025 South Sudan Budget'!B36   <- as written in D33  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=10000
    E  =D33/$D$41   <- as written in E33  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.009196739145
[34] A="[added by GiveWell] Research"
    B  ='Source 2023 Malaria Consortium '!F56   <- as written in B34  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=157373
    C  entered values: C=234751  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B41   <- as written in D34  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=45000
    E  =D34/$D$41   <- as written in E34  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.04138532615
[35] A="[added by GiveWell] External Relations"
    B  ='Source 2023 Malaria Consortium '!F62   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  entered values: C=3768  fmt #,##0
    D  ='Source 2025 South Sudan Budget'!B46   <- as written in D35  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=5000
    E  =D35/$D$41   <- as written in E35  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.004598369573
[37] A="[edited by GiveWell] TOTAL"
    B:D  =B31+B25+B16+B10+B5+B33+B34+B35   <- as written in B37  fmt #,##0
        values: B=1164815.86, C=1375600.806, D=970841
[38] A="[edited by GiveWell] Management fee (12%)"
    B:D  =B37*0.12   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=139777.9032, C=165072.0967, D=116500.92
    E  =D38/$D$41   <- as written in E38  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1071428571
[40] A="[added by GiveWell] Above-country costs"
    B  ='Source 2023 Malaria Consortium '!F94   <- as written in B40  fmt #,##0
        values: B=37760.53379
[41] A="[added by GiveWell] TOTAL (including Management fee)"
    B:D  =sum(B37:B40)   <- as written in B41  fmt #,##0
        values: B=1342354.297, C=1540672.903, D=1087341.92
[44] A="Added by GiveWell"
[45] A="Calculating additional costs (all countries)" | E="Source"
    B:D  entered values: B=2023, C=2024, D=2025
[46] A="Malaria Consortium costs, excluding research and overheads" | E="We exclude research and overhead costs here in order to be comparable to estimates of government spending from ACCESS-SMC's costing analysis, which did not include research and overheads."
    B  =B41-sum(B30,B34,B38)   <- as written in B46  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=815028.9238
    C  =C41-sum(C30,C34,C38,C10)   <- as written in C46  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=726333.8562
    D  =D41-sum(D30,D34,D38)+C10   <- as written in D46  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=911431.14
[47] A="Funding from third-party funders for Malaria Consortium's philanthropically supported SMC program" | E="Removing SPAQ costs for 2024, since these were donated by UNICEF (assuming the same cost as MC incurs), and added these 2024 SPAQ costs into Malaria Consortium's 2025 costs (line above)."
    B  ='Source 2023 Malaria Consortium '!F96   <- as written in B47  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =C10   <- as written in C47  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=185370.14
    D  entered values: D=0  fmt "$"#,##0
[48] A="Research (including third-party funding)"
    B:D  =B34   <- as written in B48  fmt "$"#,##0
        values: B=157373, C=234751, D=45000
[49] A="Overheads" | E="Including overheads related to SPAQ costs for 2024, since these will be used instead in the 2025 campaign."
    B  =sum(B30,B38)   <- as written in B49  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=369952.3732
    C  =sum(C30,C38)-(0.12*C10)   <- as written in C49  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=371973.4899
    D  =sum(D30,D38)+(0.12*C10)   <- as written in D49  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=338525.3368
[50] A="Estimate of government contributions (as a percentage of total recurrent costs)" | E="Percentage of total recurrent costs (excluding research and overheads) that were government contributions in 2015 and 2016, the years in which the ACCESS-SMC project commissioned a full costing analysis. We did not request estimates of government contributions from 2017 or 2018 or of "start-up costs" vs. "recurrent costs" for 2017 or 2018 as our understanding is that this data was not collected ag…" [note]
    B:D  entered values: B=0.1179251792, C=0.1179251792, D=0.1179251792  fmt 0.0%
[51] A="Estimate of government contributions" | E="Calculation. Assumes total recurrent costs include Malaria Consortium, government, and third-party funding for non-research expenses."
    B:D  =(B46+B47)/(1-B50)-(B46+B47)   <- as written in B51  fmt "$"#,##0
        values: B=108961.7679, C=121886.3237, D=121849.8454
[52] A="Total cost, including overheads, research, third-party funding, and government contributions" | E="Calculation."
    B:D  =sum(B46,B47,B48,B49,B51)   <- as written in B52  fmt "$"#,##0
        values: B=1451316.065, C=1640314.81, D=1416806.322
```
