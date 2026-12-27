# Reference Net Data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vestergaard data" [note]
[2] A="Cause of Loss 1: Attrition"
[3] A="Percent of LLINs surviving, 6 mos" [note] | C="***Data smoothed due to limited data points"
    B  entered values: B=0.91  fmt 0.00
[4] A="Percent of LLINs surviving, 12 mos"
    B  entered values: B=0.84  fmt 0.00
[5] A="Estimated % of LLINs surviving, 9 mos" | C="Midpoint of 6 and 12 mos"
    B  =average(B3:B4)   <- as written in B5  fmt 0.00
        values: B=0.875
[7] A="Adjustments for nets not present that may be used elsewhere" | C="Not using these in the DRC estimate right now. Might be needed depending on survey methodology"
[8] A="Of nets lost, % given away (year 1)" [note] | C="Guess based on limited data (see cell note). A lot of people report giving nets away as the reason for loss in year 1, and this seems more likely soon after distribution."
    B  entered values: B=0.9
[9] A="Percent of nets given away that are used elsewhere" [note] | C="Estimate - used to eliminate over-allocation and inaccurate self-reports from the count."
    B  entered values: B=0.5
[11] A="Cause of Loss 2: Physical damage (holes)"
[12] A="Percent too torn, 6 mos" [note] | C="***Data smoothed due to limited data points"
    B  entered values: B=0.03  fmt 0.00
[13] A="Percent too torn, 12 mos"
    B  entered values: B=0.08  fmt 0.00
[14] A="Estimated percent too torn, 9 mos" | C="Midpoint of 6 and 12 mos"
    B  =average(B12:B13)   <- as written in B14  fmt 0.00
        values: B=0.055
[16] A="Aggregate survival of Vestergaard nets"
[17] A="Total percent of nets physically surviving, 9 mos" | C="Estimated based on 6 and 12 mos results because no measurements occurred at 9 mos"
    B  =B5-B5*B14   <- as written in B17  fmt 0.00
        values: B=0.826875
```
