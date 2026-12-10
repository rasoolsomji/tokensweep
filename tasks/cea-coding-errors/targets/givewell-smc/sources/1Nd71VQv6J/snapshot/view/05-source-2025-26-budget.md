# Source 2025_26 Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Mozambique 2025/26-2026/27 Detailed Budget"
[2] A="Budget item" | B="Jul 25 - Jun 26" | C="Main cost drivers & budgeting assumptions" | D="(added by GiveWell) % of total"
[3] A="Malaria Consortium staff"
[4] A="Staff & consultancies" | C="Staff costs somewhat higher than in previous years, reflecting increased cost of living (in line with current Malaria Consortium pay scale for Mozambique)"
    B  entered values: B=1282886.702  fmt #,##0
    D  =B4/$B$47   <- as written in D4  fmt 0%
        values: D=0.1771556077
[5] A="Sub-total"
    B  =SUM(B4)   <- as written in B5  fmt #,##0
        values: B=1282886.702
[7] A="Medicines & freight"
[8] A="Medicines" | C="4 cycles; 2024/25 quantities, increased by 3.4% to account for population growth Unit cost: $0.24 for SPAQ1 and $0.26 for SPAQ2"
    B  =(1464345.6*1.034*0.24)+(5703770*1.034*0.26)   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1896793.531
    D  =B8/$B$47   <- as written in D8  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2619308549
[9] A="International freight & supply management" | C="7.5% of cost of SMC medicines"
    B  =B8*0.075   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=142259.5148
    D  =B9/$B$47   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.01964481412
[10] A="Sub-total"
    B  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=2039053.046
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities" | C="Some cost savings compared with previous years as some commodities procured for previous rounds will be re-used; after several rounds of SMC, we now also have a more accurate sense of actual need for some commodities, so can reduce the procurement of buffer stock"
    B  entered values: B=80752.56917  fmt #,##0
    D  =B13/$B$47   <- as written in D13  fmt 0%
        values: D=0.01115123451
[14] A="Supply management"
    B  entered values: B=203889.9605  fmt #,##0
    D  =B14/$B$47   <- as written in D14  fmt 0%
        values: D=0.02815544801
[15] A="Sub-total"
    B  =SUM(B13:B14)   <- as written in B15  fmt #,##0
        values: B=284642.5296
[17] A="SMC delivery"
[18] A="Planning" | C="Cost-saving factors compared with previous rouds: - Reduced need for senior-level supervision reduces per diem and care hire costs - Reduced field supervision as a result of Salama enabling targeted supervision - Some training materials/visibility materials will be re-used - More centralised planning and cost-share with Global Fund"
    B  entered values: B=19791.30435  fmt #,##0
    D  =B18/$B$47   <- as written in D18  fmt 0%
        values: D=0.002733008724
[19] A="Community engagement"
    B  entered values: B=261223.7154  fmt #,##0
    D  =B19/$B$47   <- as written in D19  fmt 0%
        values: D=0.03607274592
[20] A="Training & implementation tools"
    B  entered values: B=677163.1462  fmt #,##0
    D  =B20/$B$47   <- as written in D20  fmt 0%
        values: D=0.0935104
[21] A="Administration of SMC medicines"
    B  entered values: B=1168243.099  fmt #,##0
    D  =B21/$B$47   <- as written in D21  fmt 0%
        values: D=0.1613243132
[22] A="Supervision"
    B  entered values: B=528699.6996  fmt #,##0
    D  =B22/$B$47   <- as written in D22  fmt 0%
        values: D=0.07300887632
[23] A="M&E"
    B  entered values: B=261950.9881  fmt #,##0
    D  =B23/$B$47   <- as written in D23  fmt 0%
        values: D=0.03617317602
[24] A="Sub-total"
    B  =SUM(B18:B23)   <- as written in B24  fmt #,##0
        values: B=2917071.953
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings"
    B  entered values: B=27630  fmt #,##0
    D  =B27/$B$47   <- as written in D27  fmt 0%
        values: D=0.003815465101
[28] A="Equipment & other operational costs" | C="Minimal need for procurement of new equipment"
    B  entered values: B=15000  fmt #,##0
    D  =B28/$B$47   <- as written in D28  fmt 0%
        values: D=0.002071370847
[29] A="Overheads"
    B  entered values: B=148669.9407  fmt #,##0
    D  =B29/$B$47   <- as written in D29  fmt 0%
        values: D=0.02053003874
[30] A="Sub-total"
    B  =SUM(B27:B29)   <- as written in B30  fmt #,##0
        values: B=191299.9407
[32] A="Digitalisation"
[33] A="Staff & consultancies" | C="Cost savings compared with previous years due to reduced need for training and supervision, as well as increasingly transitioning device management/trouble-shooting to the districts"
    B  entered values: B=130077.69  fmt #,##0
    D  =B33/$B$47   <- as written in D33  fmt 0%
        values: D=0.017962609
[34] A="Other digitalisation costs"
    B  entered values: B=323412.4901  fmt #,##0
    D  =B34/$B$47   <- as written in D34  fmt 0%
        values: D=0.04466048025
[35] A="Sub-total"
    B  =SUM(B33:B34)   <- as written in B35  fmt #,##0
        values: B=453490.1801
[37] A="Research"
[38] A="Staff & consultancies" | C="This assumes a small operational research study - separate grants will be requested for larger studies"
    B  entered values: B=10000  fmt #,##0
    D  =B38/$B$47   <- as written in D38  fmt 0%
        values: D=0.001380913898
[39] A="Other research costs"
    B  entered values: B=40000  fmt #,##0
    D  =B39/$B$47   <- as written in D39  fmt 0%
        values: D=0.005523655593
[40] A="Sub-total"
    B  =SUM(B38:B39)   <- as written in B40  fmt #,##0
        values: B=50000
[42] A="External relations"
[43] A="Staff & consultancies"
    B  entered values: B=0  fmt #,##0
    D  =B43/$B$47   <- as written in D43  fmt 0%
        values: D=0
[44] A="Other external relations costs"
    B  entered values: B=23136.75889  fmt #,##0
    D  =B44/$B$47   <- as written in D44  fmt 0%
        values: D=0.003194987192
[45] A="Sub-total"
    B  =SUM(B43:B44)   <- as written in B45  fmt #,##0
        values: B=23136.75889
[47] A="TOTAL (excl. management fee)"
    B  =B30+B24+B15+B10+B5+B35+B40+B45   <- as written in B47  fmt #,##0
        values: B=7241581.11
[49] A="Management fee" | C="Management fee at 12%"
    B  =B47*0.12   <- as written in B49  fmt #,##0
        values: B=868989.7332
[51] A="TOTAL (incl. management fee)"
    B  =B47+B49   <- as written in B51  fmt #,##0
        values: B=8110570.843
```
