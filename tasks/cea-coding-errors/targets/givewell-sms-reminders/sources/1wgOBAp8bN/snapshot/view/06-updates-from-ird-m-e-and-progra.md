# Updates from IRD M&E and progra

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Implementation costs per eligible child, low coverage districts"
[3] D="% change"
    B:C  entered values: B=2021, C=2022
[4] A="Total implementation costs, annual"
    B  entered values: B=3473768  fmt "$"#,##0
    C  =B23   <- as written in C4  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=3861351
    D  =(C4-B4)/B4   <- as written in D4  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.1115742329
[5] A="Infant population in low coverage districts" [note]
    B  =1749785*0.32   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=559931.2
    C  =Costs!C24   <- as written in C5  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1209087.338
    D  =(C5-B5)/B5   <- as written in D5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=1.159349823
[6] A="% of population that is eligible for mCCts"
    B  entered values: B=0.9  fmt 0%
    C  =Costs!C25   <- as written in C6  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.65
    D  =(C6-B6)/B6   <- as written in D6  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=-0.2777777778
[8]
    A,C  =Costs!A28   <- as written in A8  (pattern 1 of 2 in this row)
        values: A=Total additional (non-incentive) costs p…, C=7.36927975
    B  entered values: B=4.05  fmt "$"#,##0.00
    D  =(C8-B8)/B8   <- as written in D8  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.8195752469
[9]
    A,C  =Costs!A31   <- as written in A9  (pattern 1 of 2 in this row)
        values: A=Total costs per eligible infant (current…, C=11.16482418
    B  entered values: B=9.5  fmt "$"#,##0.00
    D  =(C9-B9)/B9   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.175244651
[18] A="Source: IRD, email to GiveWell, December 2022 (unpublished)"
[19] A="Item" | B="Implementation" | C="Incentives" | D="Total"
[20] A="Original approved budget Y1-Y3"
    B:D  entered values: B=9913126, C=15086874, D=25000000  fmt #,##0
[21] A="Roll over estimates:"
[22] A="Estimated savings (from Y1-Y3 budget) for roll over"
    B:D  entered values: B=728925, C=7422712, D=8151637  fmt #,##0
[23] A="Y4 Budget"
    B:D  entered values: B=3861351, C=4008590, D=7869941  fmt #,##0
[24] A="Difference"
    B:D  entered values: B=-3132426, C=3414122, D=281696  fmt #,##0
```
