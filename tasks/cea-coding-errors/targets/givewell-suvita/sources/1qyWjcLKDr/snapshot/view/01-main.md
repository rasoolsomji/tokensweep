# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Calculations for development benefits for New Incentives"
[3] A="SMC units of value per treatment-year" | C="From SMC CEA" [note]
    B  entered values: B=0.136  fmt 0.00
[4] A="Development effects of vaccination vs. SMC" | C="See 'Development effects estimation model' tab"
    B  ='Development effects estimation '!D8   <- as written in B4  fmt 0%
        values: B=0.523255814
[5] A="Vaccination value per treatment-year" | C="Calculation"
    B  =B3*B4   <- as written in B5  fmt 0.00
        values: B=0.0711627907
[6] A="Number of years of protection provided by vaccination" | C="Assume equivalent of 7 full years of protection" [note]
    B  entered values: B=7
[8] A="Units of value per vaccinated infant in cohort"
    B  =B5*B6   <- as written in B8  fmt 0.0
        values: B=0.4981395349
```
