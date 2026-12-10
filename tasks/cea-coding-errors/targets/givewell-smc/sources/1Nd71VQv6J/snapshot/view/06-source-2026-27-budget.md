# Source 2026_27 Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, SMC Mozambique 2025/26-2026/27 Detailed Budget"
[2] A="Budget item" | B="Jul 26 - Jun 27" | C="Main cost drivers & budgeting assumptions" | D="(added by GiveWell) % of total"
[3] A="Malaria Consortium staff"
[4] A="Staff & consultancies" | C="Anticipated increase of cost living allowance"
    B  entered values: B=1336067.327  fmt #,##0
    D  =B4/$B$51   <- as written in D4  fmt 0%
        values: D=0.1610682881
[5] A="Sub-total"
    B  =SUM(B4)   <- as written in B5  fmt #,##0
        values: B=1336067.327
[7] A="Medicines & freight"
[8] A="Medicines" | C="2025/26 cost increased by 3.4% to account for population growth"
    B  entered values: B=1961285  fmt #,##0
    D  =B8/$B$51   <- as written in D8  fmt 0%
        values: D=0.2364407924
[9] A="International freight & supply management" | C="7.5% of cost of medicines"
    B  entered values: B=147096  fmt #,##0
    D  =B9/$B$51   <- as written in D9  fmt 0%
        values: D=0.01773301422
[10] A="Sub-total"
    B  =SUM(B8:B9)   <- as written in B10  fmt #,##0
        values: B=2108381
[12] A="Country-level SMC commodities"
[13] A="Other SMC commodities" | C="Some further cost savings as commodities will be re-used and some supply chain costs are expected to be absorbed by the health system - while quantities increase due to population growth"
    B  entered values: B=78023.71542  fmt #,##0
    D  =B13/$B$51   <- as written in D13  fmt 0%
        values: D=0.009406072598
[14] A="Supply management"
    B  entered values: B=185866.2451  fmt #,##0
    D  =B14/$B$51   <- as written in D14  fmt 0%
        values: D=0.02240692314
[15] A="Sub-total"
    B  =SUM(B13:B14)   <- as written in B15  fmt #,##0
        values: B=263889.9605
[17] A="SMC delivery"
[18] A="Planning" | C="Moderate cost increases in line with population growth on most budget lines, except supervision and M&E, where some costs are expected to be absorbed by the health system"
    B  entered values: B=19728.06324  fmt #,##0
    D  =B18/$B$51   <- as written in D18  fmt 0%
        values: D=0.002378297343
[19] A="Community engagement"
    B  entered values: B=271320.1581  fmt #,##0
    D  =B19/$B$51   <- as written in D19  fmt 0%
        values: D=0.03270873594
[20] A="Training & implementation tools"
    B  entered values: B=698238.8933  fmt #,##0
    D  =B20/$B$51   <- as written in D20  fmt 0%
        values: D=0.08417550595
[21] A="Administration of SMC medicines"
    B  entered values: B=1291354.561  fmt #,##0
    D  =B21/$B$51   <- as written in D21  fmt 0%
        values: D=0.1556779844
[22] A="Supervision"
    B  entered values: B=508496.6957  fmt #,##0
    D  =B22/$B$51   <- as written in D22  fmt 0%
        values: D=0.06130132114
[23] A="M&E"
    B  entered values: B=252014.2292  fmt #,##0
    D  =B23/$B$51   <- as written in D23  fmt 0%
        values: D=0.03038132859
[24] A="Sub-total"
    B  =SUM(B18:B23)   <- as written in B24  fmt #,##0
        values: B=3041152.601
[26] A="Malaria Consortium operational costs"
[27] A="Travel & meetings"
    B  entered values: B=27630  fmt #,##0
    D  =B27/$B$51   <- as written in D27  fmt 0%
        values: D=0.00333090759
[28] A="Equipment & other operational costs" | C="No new equipment required"
    B  entered values: B=0  fmt #,##0
    D  =B28/$B$51   <- as written in D28  fmt 0%
        values: D=0
[29] A="Overheads"
    B  entered values: B=145669.9407  fmt #,##0
    D  =B29/$B$51   <- as written in D29  fmt 0%
        values: D=0.01756109704
[30] A="Sub-total"
    B  =SUM(B27:B29)   <- as written in B30  fmt #,##0
        values: B=173299.9407
[32] A="Digitalisation"
[33] A="Staff & consultancies" | C="Some further cost savings as digitalisation becomes routine, e.g. reduced supervision and transfer of additional responsibilities to districts"
    B  entered values: B=135571.75  fmt #,##0
    D  =B33/$B$51   <- as written in D33  fmt 0%
        values: D=0.01634371955
[34] A="Other digitalisation costs"
    B  entered values: B=273360.3162  fmt #,##0
    D  =B34/$B$51   <- as written in D34  fmt 0%
        values: D=0.0329546852
[35] A="Sub-total"
    B  =SUM(B33:B34)   <- as written in B35  fmt #,##0
        values: B=408932.0662
[37] A="Research"
[38] A="Staff & consultancies" | C="This assumes a small operational research study - separate grants will be requested for larger studies"
    B  entered values: B=10000  fmt #,##0
    D  =B38/$B$51   <- as written in D38  fmt 0%
        values: D=0.001205540206
[39] A="Other research costs"
    B  entered values: B=40000  fmt #,##0
    D  =B39/$B$51   <- as written in D39  fmt 0%
        values: D=0.004822160825
[40] A="Sub-total"
    B  =SUM(B38:B39)   <- as written in B40  fmt #,##0
        values: B=50000
[42] A="External relations"
[43] A="Staff & consultancies"
    B  entered values: B=0  fmt #,##0
    D  =B43/$B$51   <- as written in D43  fmt 0%
        values: D=0
[44] A="Other external relations costs"
    B  entered values: B=24559.68379  fmt #,##0
    D  =B44/$B$51   <- as written in D44  fmt 0%
        values: D=0.002960768627
[45] A="Sub-total"
    B  =SUM(B43:B44)   <- as written in B45  fmt #,##0
        values: B=24559.68379
[47] A="TOTAL (excl. management fee)"
    B  =B30+B24+B15+B10+B5+B35+B40+B45   <- as written in B47  fmt #,##0
        values: B=7406282.579
[49] A="Management fee" | C="Management fee at 12%"
    B  =B47*0.12   <- as written in B49  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=888753.9095
    D  =B49/$B$51   <- as written in D49  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1071428571
[51] A="TOTAL (incl. management fee)"
    B  =B47+B49   <- as written in B51  fmt #,##0
        values: B=8295036.489
```
