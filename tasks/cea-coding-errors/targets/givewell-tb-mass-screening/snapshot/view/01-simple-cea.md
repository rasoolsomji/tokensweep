# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Simple CEA"
[2] B="India" | C="Notes"
[3] A="Total population" | C="Arbitrary"
    B  entered values: B=1000000  fmt #,##0
[4] A="Cost per person" | C="From "Costs" tab"
    B  =Costs!$H$14   <- as written in B4  fmt "$"#,##0.00
        values: B=6.519822751
[5] A="Program cost" | C="Calc"
    B  =B3*B4   <- as written in B5  fmt "$"#,##0
        values: B=6519822.751
[6] A="Mortality benefits"
[7] A="Total direct deaths averted per million population over 20 years, discounted" | C="From "CEA" tab"
    B  =CEA!$B$15   <- as written in B7  fmt #,##0
        values: B=628.1083249
[8] A="Sequelae-induced deaths averted per death averted" | C="From "CEA" tab"
    B  =CEA!$B$17   <- as written in B8  fmt #,##0.0
        values: B=0.74
[9] A="Number of deaths averted" | C="Calc"
    B  =B7*(1+B8)   <- as written in B9  fmt #,##0
        values: B=1092.908485
[10] A="$ / death averted" | C="Calc"
    B  =B5/B9   <- as written in B10  fmt "$"#,##0
        values: B=5965.57062
[11] A="Moral weight for each death averted based on age distribution of tuberculosis mortality" | C="From "Moral weights" tab"
    B  ='Moral weights'!$B$9   <- as written in B11  fmt #,##0
        values: B=54.65706893
[12] A="Initial cost-effectiveness estimate" | C="Calc" [note]
    B  =B11/B10/0.00335   <- as written in B12  fmt #,##0.0
        values: B=2.734950938
[13] A="Benefit streams (% of total)"
[14] A="Mortality benefits" | C="Calc"
    B  =1-sum(B15:B16)   <- as written in B14  fmt 0%
        values: B=0.5367104917
[15] A="Morbidity benefits" | C="From "CEA" tab"
    B  =CEA!B61   <- as written in B15  fmt 0%
        values: B=0.3144453956
[16] A="Medical costs averted" | C="From "CEA" tab"
    B  =CEA!B62   <- as written in B16  fmt 0%
        values: B=0.1488441126
[17] A="Final cost-effectiveness (after all adjustments)" | C="Calc"
    B  =B12/B14   <- as written in B17  fmt 0.0
        values: B=5.095765744
```
