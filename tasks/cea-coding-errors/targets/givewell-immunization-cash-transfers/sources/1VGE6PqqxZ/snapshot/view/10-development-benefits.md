# Development benefits

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A:D  ='CEA Main'!A1   <- as written in A1
        values: A=Group:, B=High coverage districts, C=Low coverage districts, D=Notes
[2] A="Units of value from development effects per counterfactually vaccinated infant in cohort, New Incentives" | D="New Incentives CEA"
    B  entered values: B=0.4875575598  fmt 0.00
    C  =$B2   <- as written in C2  fmt 0.00
        values: C=0.4875575598
[3] A="Probabilty of death from vaccine-preventable diseases for unvaccinated" | D="From "CEA Main" tab"
    B:C  ='CEA Main'!B21   <- as written in B3  fmt 0.00%
        values: B=0.01389498493, C=0.01843478117
[4] A="Probabilty of death from vaccine-preventable diseases for unvaccinated, New Incentives" | D="New Incentives CEA"
    B  entered values: B=0.0295699888  fmt 0.00%
    C  =$B4   <- as written in C4  fmt 0.00%
        values: C=0.0295699888
[5] A="Adjustment factor" | D="We scale down development effects based on lower probability of death among unvaccinated, relative to settings where New Incentives operates."
    B:C  =B3/B4   <- as written in B5  fmt #,##0.00
        values: B=0.4699015961, C=0.6234287504
[6] A="Units of value from development effects per counterfactually vaccinated infant in cohort, mCCTs" | D="Calculation"
    B:C  =B2*B5   <- as written in B6  fmt 0.00
        values: B=0.2291040755, C=0.3039574002
```
