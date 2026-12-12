# Source Funds in bank & committe

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Income as of 31st March 2021" [note] | B="USD"
[2] A="Philanthropic funds received by Malaria Consortium (excl. US)"
    B  entered values: B=-165609746  fmt #,##0
[3] A="Philanthropic funds received by Malaria Consortium US"
    B  entered values: B=-6329532.73  fmt #,##0
[4] A="Interest on SMC income"
    B  entered values: B=-1414585.37  fmt #,##0
[5] A="TOTAL"
    B  =SUM(B2:B4)   <- as written in B5  fmt #,##0
        values: B=-173353864.1
[7] A="Expenditure as of 31 March 2021" | B="USD"
[8] A="Total spend"
    B  entered values: B=66311489.97  fmt #,##0
[9] A="Management fee (10% until 31/12/2018)"
    B  entered values: B=1495192.7  fmt #,##0
[10] A="Management fee (12% from 01/01/2019)"
    B  entered values: B=6163147.434  fmt #,##0
[11] A="TOTAL"
    B  =SUM(B8:B10)   <- as written in B11  fmt #,##0
        values: B=73969830.1
[13] A="Funds in the bank as of 31 March 2021"
    B  =B5+B11   <- as written in B13  fmt #,##0
        values: B=-99384033.98
[16] A="Committed funds as of 31 March 2021" | B="USD"
[17] A="SPAQ 2021*"
    B  entered values: B=10536180  fmt #,##0
[18] A="Freight 2021*"
    B  entered values: B=899547.8  fmt #,##0
[19] A="Management fee (12%)"
    B  =SUM(B17:B18)*0.12   <- as written in B19  fmt #,##0
        values: B=1372287.336
[20] A="TOTAL"
    B  =SUM(B17:B19)   <- as written in B20  fmt #,##0
        values: B=12808015.14
[21] A="*excl. SPAQ and freight for Borno, as this was not anticipated in March 2021"
[23] A="Balance after committed funds"
    B  =B13+B20   <- as written in B23  fmt #,##0
        values: B=-86576018.85
```
