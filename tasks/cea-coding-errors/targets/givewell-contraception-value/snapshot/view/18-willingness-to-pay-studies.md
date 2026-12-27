# Willingness to pay studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Units of value implied by willingness-to-pay"
[2] B="Individual" | C="Household" | D="Notes"
[3] A="Willingness to pay, upper bound" | D="See sourcing and reasoning in our write-up here."
    B:C  entered values: B=60, C=60  fmt "$"#,##0
[4] A="Willingness to pay, lower bound" | D="See sourcing and reasoning in our write-up here."
    B:C  entered values: B=5, C=5  fmt "$"#,##0
[5] A="Baseline consumption" | D="Rough guess, based on GiveDirectly CEA (~$300 per person, household size of ~5)"
    B:C  entered values: B=300, C=1500  fmt "$"#,##0
[6] A="Number of people" | D="Assumption"
    B  entered values: B=1  fmt #,##0
    C  entered values: C=5
[7] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | D="Source: GiveWell moral weights"
    B:C  entered values: B=1.44, C=1.44  fmt 0.00
[8] A="Units of value, upper" | D="Calculation"
    B:C  =ln(1+B3/(B5-B3))*B7*B6   <- as written in B8  fmt 0.0
        values: B=0.3213267139, C=0.2939183605
[9] A="Units of value, lower" | D="Calculation"
    B:C  =ln(1+B4/(B5-B4))*B7*B6   <- as written in B9  fmt 0.00
        values: B=0.02420225038, C=0.02404008911
```
