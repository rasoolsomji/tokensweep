# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source"
[2] A="Nutritional International contributions, as a percentage of total costs" | C="We think that NI and in-kind government contributions are the two contributors to this program. We are unaware of support being provided by other philanthropic actors or the domestic government."
    B  =1-B3   <- as written in B2  fmt 0%
        values: B=0.7
[3] A="In-kind government contributions, as a percentage of total costs" | C="Helen Keller International cost per supplement, 2024" [note]
    B  entered values: B=0.3  fmt 0%
[4] A="Nutritional International spending, Y1-Y2" | C="See "NI spending" tab."
    B  ='NI spending'!B22   <- as written in B4  fmt "$"#,##0
        values: B=5542550
[5] A="Supplements delivered, Y1-Y2" | C="See "Supplements delivered" tab."
    B  ='Supplements delivered'!H19   <- as written in B5  fmt #,##0
        values: B=10258515.75
[6] A="Cost per supplement, NI only (unadjusted)" | C="Calculation"
    B  =B4/B5   <- as written in B6  fmt "$"#,##0.00
        values: B=0.5402877118
[7] A="Total cost per child covered per supplementation round (unadjusted)"
    B  =B6/(1-$B$3)   <- as written in B7  fmt "$"#,##0.00
        values: B=0.7718395882
[8] A="Nutrition International budget, Y5"
    B  ='NI spending vs. budgets'!F15   <- as written in B8  fmt "$"#,##0
        values: B=4422501
[9] A="Nutrition International budget, Y1-Y2 average"
    B  =AVERAGE('NI spending vs. budgets'!B15:C15)   <- as written in B9  fmt "$"#,##0
        values: B=3501744.847
[10] A="Ratio, Y5 to Y1-Y2 budget"
    B  =B8/B9   <- as written in B10  fmt 0.00
        values: B=1.262942103
[11] A="Adjusted cost per child covered per supplement round, best guess for Y5" | C="We adjust the estimated cost per supplement upward to account for the fact that NI expects to spend significantly more in Y5 than in Years 1 and 2 (for which we have data on supplements delivered). We are unsure of the exact reason for the higher budget in Year 5, but we do not think that the target population has increased proportionally, so we adjust the cost per supplement upward to account for…"
    B  =B7*B10   <- as written in B11  fmt "$"#,##0.00
        values: B=0.9747887126
[13] A="Sensitivity check: what happens to CE if NI spent all of the funding we granted in Y1-Y2?"
[14] A="Y1-Y2 budget (full)"
    B  =SUM('NI spending vs. budgets'!B15:C15)   <- as written in B14  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=7003489.693
[15] A="Supplements delivered, Y1-Y2" | C="See "Supplements delivered" tab."
    B  ='Supplements delivered'!H19   <- as written in B15  fmt #,##0
        values: B=10258515.75
[16] A="Cost per supplement, NI only (unadjusted)"
    B  =B14/B15   <- as written in B16  fmt "$"#,##0.00
        values: B=0.6827000967
[17] A="Total cost per child covered per supplementation round"
    B  =B16/(1-$B$3)   <- as written in B17  fmt "$"#,##0.00
        values: B=0.9752858524
[18] A="Cost per supplement, adjusted, best guess for Y5"
    B  =B17*B10   <- as written in B18  fmt "$"#,##0.00
        values: B=1.231729565
[19]
    B  =B18/B11   <- as written in B19  fmt 0%
        values: B=1.2635862
```
