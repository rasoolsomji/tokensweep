# Standard inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Discount rate" | D="Source:" | E="https://docs.google.com/document/d/1g2tf7Fu8-iG_8TgnJkEx9G5TlEyrcv7PXPokmPZaUMc/edit"
    B  entered values: B=0.04  fmt 0%
[3] A="Age of death" | B="DALYs (weighted)" [note] | D="Source" | E="https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJC4/edit#gid=324518670"
[4]
    A:B  entered values: A=0, B=33.07
[5]
    A:B  entered values: A=5, B=36.53
[6]
    A:B  entered values: A=15, B=36.9
[7]
    A:B  entered values: A=30, B=29.77
[8]
    A:B  entered values: A=45, B=20.41
[9]
    A:B  entered values: A=60, B=11.85
[10]
    A:B  entered values: A=70, B=7.09
[12] A="GiveWell moral wights" | D="Source" | E="https://docs.google.com/document/d/1hOQf6Ug1WpoicMyFDGoqH7tmf3Njjc15Z1DGERaTbnI/edit#"
[13] A="Conversion from one year of doubled consumption to DALYs"
    B  =1/2.3   <- as written in B13  fmt #,##0.000
        values: B=0.4347826087
[14] A="Example increase in income"
    B  entered values: B=0.05  fmt 0%
[15] A="Example conversion calculation" | C="see formula in the cell"
    B  =B13*(ln(1+B14)/ln(2))   <- as written in B15  fmt 0.0000
        values: B=0.0306040556
[18] A="NB older sources used a coefficient of 2.8" | E="https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
```
