# Revenue generation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This tab estimates how much the intervention increases kiln owners' profits, to get a sense of their potential willingness to pay for the training"
[3] A="Variable" | B="Value" | C="Unit" | D="Comment" | E="Source"
[4] A="Total bricks produced per kiln" | C="bricks/year" | E="Brooks, table S24"
    B  entered values: B=6152000  fmt #,##0
[5] A="Cost per brick" | C="INR" | E="Based on Googling and ChatGPT"
    B  entered values: B=4
[6] A="INR to USD"
    B  entered values: B=0.012
[7] A="Revenue" | C="$" | D="Note that this agrees with ChatGPT's calculation"
    B  =B4*B5*B6   <- as written in B7  fmt [$$]#,##0
        values: B=295296
[9] A="Cost for staff" | C="%" | E="https://www.researchgate.net/publication/361734684_An_Analytical_Study_on_Production_Cost_of_Brick_Industry_with_Considering_Social_Cost_and_Benefits_With_special_reference_to_Western_Uttar_Pradesh_India"
    B  entered values: B=0.33  fmt 0%
[10] A="Cost for fuel" | C="%" | E="https://www.researchgate.net/publication/361734684_An_Analytical_Study_on_Production_Cost_of_Brick_Industry_with_Considering_Social_Cost_and_Benefits_With_special_reference_to_Western_Uttar_Pradesh_India"
    B  entered values: B=0.3  fmt 0%
[12] A="Profit margin" | C="%" | D="m = (r - c)/r"
    B  entered values: B=0.25  fmt 0%
[13] A="Costs" | C="$" | D="mr = r - c"
    B  =B7*(1-B12)   <- as written in B13  fmt [$$]#,##0
        values: B=221472
[14] A="Fuel costs"
    B  =B10*B13   <- as written in B14  fmt [$$]#,##0
        values: B=66441.6
[15] D="c = r - mr = r * (1 - m)"
[16] A="Reduction in fuel costs" | C="% change" | E="Brooks"
    B  entered values: B=0.115  fmt 0.00%
[17] A="Increase in profit" | C="$"
    B  =B14*B16   <- as written in B17  fmt [$$]#,##0
        values: B=7640.784
[18] A="Variable cost as a % of increase in profit" | C="%"
    B  ='CEA-Health'!B28/B17   <- as written in B18  fmt 0.00%
        values: B=0.0746588909
```
