# Source Funds in bank (2023)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Room for more funding analysis, 2023"
[2] A="Philanthropic income for SMC as of 30 April 2023" | B="USD"
[3] A="Philanthropic funds received by Malaria Consortium"
    B  entered values: B=-387602830  fmt #,##0
[4] A="Philanthropic funds received by Malaria Consortium US"
    B  entered values: B=-8543274  fmt #,##0
[5] A="Interest on SMC income"
    B  entered values: B=-5730532  fmt #,##0
[6] A="TOTAL"
    B  entered values: B=-401876636  fmt #,##0
[8] A="Philanthropic expenditure on SMC as of 30 April 2023" | B="USD"
[9] A="Total spend"
    B  entered values: B=194877276.6  fmt #,##0
[10] A="Management fee (10% until 31/12/2018)"
    B  entered values: B=1495192.7  fmt #,##0
[11] A="Management fee (12% from 01/01/2019)"
    B  entered values: B=21591041.82  fmt #,##0
[12] A="TOTAL"
    B  =SUM(B9:B11)   <- as written in B12  fmt #,##0
        values: B=217963511.1
[14] A="Funds in the bank as of 30 April 2022"
    B  =B6+B12   <- as written in B14  fmt #,##0
        values: B=-183913124.9
[17] A="Philanthropic expenditure committed but not yet incurred as of 30 April 2023" | B="USD"
[18] A="SPAQ for South Sudan 2023"
    B  entered values: B=99960  fmt #,##0
[19] A="Artemeter-lumefantrine for South Sudan 2023"
    B  entered values: B=11657.5  fmt #,##0
[20] A="SPAQ for Mozambique 2023/24"
    B  entered values: B=1479399.3  fmt #,##0
[21] A="Management fee (12%)"
    B  =SUM(B18:B20)*0.12   <- as written in B21  fmt #,##0
        values: B=190922.016
[22] A="TOTAL"
    B  =SUM(B18:B21)   <- as written in B22  fmt #,##0
        values: B=1781938.816
[24] A="Philanthropic grants for SMC committed but not yet received as of 30 April 2023" | B="USD"
[25] A="-"
    B  entered values: B=0  fmt #,##0
[26] A="TOTAL"
    B  =SUM(B25)   <- as written in B26  fmt #,##0
        values: B=0
[28] A="Balance after committed funds as of 30 April 2023"
    B  =B14+B22+B26   <- as written in B28  fmt #,##0
        values: B=-182131186.1
```
