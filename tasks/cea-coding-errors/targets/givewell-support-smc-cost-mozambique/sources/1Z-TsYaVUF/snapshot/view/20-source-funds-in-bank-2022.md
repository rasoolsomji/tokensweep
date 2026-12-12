# Source Funds in bank (2022)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Philanthropic income for SMC as of 30 April 2022" | B="USD"
[2] A="Philanthropic funds received by Malaria Consortium (excl. US)"
    B  entered values: B=-311084743.5  fmt #,##0
[3] A="Philanthropic funds received by Malaria Consortium US"
    B  entered values: B=-7048447.18  fmt #,##0
[4] A="Interest on SMC income"
    B  entered values: B=-1460898.93  fmt #,##0
[5] A="TOTAL"
    B  =SUM(B2:B4)   <- as written in B5  fmt #,##0
        values: B=-319594089.6
[7] A="Philanthropic expenditure on SMC as of 30 April 2022" | B="USD"
[8] A="Total spend"
    B  entered values: B=129506604.8  fmt #,##0
[9] A="Management fee (10% until 31/12/2018)"
    B  entered values: B=1495192.7  fmt #,##0
[10] A="Management fee (12% from 01/01/2019)"
    B  entered values: B=13746561.21  fmt #,##0
[11] A="TOTAL"
    B  =SUM(B8:B10)   <- as written in B11  fmt #,##0
        values: B=144748358.7
[13] A="Funds in the bank as of 30 April 2022"
    B  =B5+B11   <- as written in B13  fmt #,##0
        values: B=-174845730.9
[16] A="Philanthropic expenditure committed but not yet incurred as of 30 April 2022" | B="USD"
[17] A="2022/23 SPAQ order for Mozambique"
    B  entered values: B=1436310  fmt #,##0
[18] A="Remaining 2022 SPAQ orders for Nigeria"
    B  entered values: B=1592590.228  fmt #,##0
[19] A="2022 SPAQ order for South Sudan"
    B  entered values: B=28080  fmt #,##0
[20] A="2022 A/L order for South Sudan"
    B  entered values: B=5024.78  fmt #,##0
[21] A="Remaining 2022 DP order for Uganda"
    B  entered values: B=3447.19  fmt #,##0
[22] A="Management fee (12%)"
    B  =SUM(B17:B21)*0.12   <- as written in B22  fmt #,##0
        values: B=367854.2638
[23] A="TOTAL"
    B  =SUM(B17:B22)   <- as written in B23  fmt #,##0
        values: B=3433306.462
[25] A="Philanthropic grants for SMC committed but not yet received as of 30 April 2022" | B="USD"
[26] A="-"
    B  entered values: B=0  fmt #,##0
[27] A="TOTAL"
    B  =SUM(B26)   <- as written in B27  fmt #,##0
        values: B=0
[29] A="Balance after committed funds as of 30 April 2022"
    B  =B13+B23+B27   <- as written in B29  fmt #,##0
        values: B=-171412424.4
```
