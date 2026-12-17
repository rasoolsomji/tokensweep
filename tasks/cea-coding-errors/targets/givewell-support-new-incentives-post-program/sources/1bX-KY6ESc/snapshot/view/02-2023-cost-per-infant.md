# 2023 cost per infant

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Note: In 2023, we used the following methodology to calculate our best guess of New Incentives' future cost per child: 1) Rather than averaging cost data from several previous program years, we use cost data from the most recent program year as we believe it is a better indicator of future costs (cost per infant has been decreasing each year so averaging over multiple years seems likely to overest…"
[4] B="Cost per child in most recent program year (2022)"
[6] B="Average exchange rate New Incentives received in 2022 (naira per USD)"
    C  entered values: C=668
[7] B="Cost per child at that exchange rate"
    C  entered values: C=18.1  fmt "$"#,##0.00
[9] B="Proportion of New Incentives' expenses incurred in USD"
    C  entered values: C=0.25  fmt 0%
[10] B="Proportion of New Incentives' expenses incurred in naira"
    C  entered values: C=0.75  fmt 0%
[12] B="Current cost per child assumption (2023)"
[14] B="Cost per child assuming less favorable exchange rate"
[15] B="Exchange rate we assume New Incentives will receive in 2023 (naira per dollar)"
    C  entered values: C=650
[16] B="Cost per child at that exchange rate"
    C  =((C7*C10)*C6/C15)+C7*C9   <- as written in C16  fmt "$"#,##0.00
        values: C=18.47592308
[18] B="Adjustment for increase in measles 2 incentive" [note]
[19] B="Increase in measles 2 incentive (naira)"
    C  entered values: C=500
[20] B="Increase in measles 2 incentive (USD)"
    C  =C19/C15   <- as written in C20  fmt "$"#,##0.00
        values: C=0.7692307692
[21] B="Target measles 2 vaccination rate" [note]
    C  entered values: C=0.880163  fmt 0%
[22] B="Increase in measles 2 incentive (USD), adjusted for vaccination rate"
    C  =C20*C21   <- as written in C22  fmt "$"#,##0.00
        values: C=0.6770484615
[23] B="Cost per child, including increased measles 2 incentive"
    C  =C16+C22   <- as written in C23  fmt "$"#,##0.00
        values: C=19.15297154
[25] B="Adjustment for repeat enrollments" [note]
[26] B="Current best guess of the % of total enrollments that are repeat enrollments"
    C  ='2019-2022 per-year analysis'!G11   <- as written in C26  fmt 0.00%
        values: C=0.09972377778
[28] B="Best guess 2023 cost per child, adjusted for repeat enrollments"
    C  =C23/(1-C26)   <- as written in C28  fmt "$"#,##0.00
        values: C=21.27455004
```
