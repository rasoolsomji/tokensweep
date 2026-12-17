# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="New Incentives cost per infant immunized"
[3] A="Summary"
[4] B="Current best guess of 2024-2026 cost per child"
[5] A="Cost of the program per enrolled infant, New Incentives"
    B  ='Projected 2024 cost per child'!C21   <- as written in B5  fmt "$"#,##0.00
        values: B=18.21259225
[6] A="Government cost per additional (counterfactual) full immunization"
    B  ='Government and Gavi costs'!C36   <- as written in B6  fmt "$"#,##0.00
        values: B=34.28597591
[7] A="Gavi cost per additional (counterfactual) full immunization"
    B  ='Government and Gavi costs'!C37   <- as written in B7  fmt "$"#,##0.00
        values: B=28.63798472
```
