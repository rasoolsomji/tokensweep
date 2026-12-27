# Consumption benefits

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A:D  ='CEA Main'!A1   <- as written in A1
        values: A=Main calculations, B=High coverage districts, C=Low coverage districts, D=Notes
[2] D="Set in "CEA Main" tab. Do not adjust values in this spreadsheet."
    A:C  ='CEA Main'!A6   <- as written in A2
        values: A=Incentive amount per visit (USD, grant p…, B=0, C=0.9060955519
[3] A="Total increase in ln(consumption) per person per transfer" | D="From New Incentives CEA" [note]
    B  entered values: B=0.00387674  fmt 0.000
    C  =$B3   <- as written in C3  fmt 0.000
        values: C=0.00387674
[4] A="Household size" | D="Based on MICS 2018-2019 survey data for Sindh. "Summary Table of Survey Implementation and the survey population," p. i."
    B:C  entered values: B=6.5, C=6.5
[5] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | D="Moral weights"
    B  entered values: B=1.44
    C  =$B5   <- as written in C5
        values: C=1.44
[6] A="Units of value from consumption per person receiving incentive from New Incentives" | D="Calculation"
    B:C  =B3*B4*B5   <- as written in B6  fmt 0.000
        values: B=0.0362862864, C=0.0362862864
[7] A="New Incentives incentive size (current USD)" | D="From New Incentives CEA" [note]
    B  entered values: B=8.28  fmt "$"#,##0.00
    C  =$B7   <- as written in C7  fmt "$"#,##0.00
        values: C=8.28
[8] A="mCCTs incentive amount (current USD)" | D="Calculation. 6 visits."
    B:C  =B2*6   <- as written in B8  fmt "$"#,##0.00
        values: B=0, C=5.436573311
[9] A="Adjustment for spending power - North West Nigeria during New Incentives trial vs. Pakistan today" | D="See linked cells"
    B:C  ='Effect size - mCCTs'!B21   <- as written in B9  fmt 0.00
        values: B=1.1, C=1.1
[10] A="Adjustment for lower effect of mobile vs. direct cash transfers" | D="Guess" [note]
    B  entered values: B=0.7  fmt #,##0.00
    C  =$B10   <- as written in C10  fmt #,##0.00
        values: C=0.7
[11] A="Encashment rate, i.e., percent who redeem incentive" | D="See linked cells"
    B:C  =Costs!B9   <- as written in B11  fmt 0.00
        values: B=1, C=1
[12] A="Adjustment for lower/higher consumption in areas with lower/higher baseline vaccination rates" | D="Groups with lower vaccination rates might also be poorer, which could cause effects as a percentage of consumption to be higher. We include a small adjustment for this."
    B:C  entered values: B=0.9, C=1.1  fmt 0.00
[13] A="Units of value from consumption per person receiving incentive from mCCTs" | D="Calculation"
    B:C  =B6*(B8/B7)*B9*B10*B11*B12   <- as written in B13  fmt 0.000
        values: B=0, C=0.02017998534
```
