# Coverage projection

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    B:D  entered values: B=2023, C=2024, D=2025
[2] A="Target population for SMC (mean per cycle)" | E="See https://files.givewell.org//files/DWDA%202009/Malaria%20Consortium/2025_SMC_Budget_South_Sudan.xlsx"
    B:D  entered values: B=61986, C=76457.24, D=77680  fmt #,##0
[4] A="Average coverage across cycles" | E="See 2023 coverage rate analysis here. Assumed the same coverage in 2024 and 2025."
    B  =average(88.9%,89.5%,88.1%,88.1%)   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.8865
    C:D  =B4   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.8865, D=0.8865
[5] A="Number of cycles" | E="See https://files.givewell.org//files/DWDA%202009/Malaria%20Consortium/2025_SMC_Budget_South_Sudan.xlsx"
    B:D  entered values: B=4, C=5, D=5  fmt #,##0
[6] A="Person-months of coverage" | E="Calculation"
    B:D  =B4*B5*B2   <- as written in B6  fmt #,##0
        values: B=219802.356, C=338896.7163, D=344316.6
```
