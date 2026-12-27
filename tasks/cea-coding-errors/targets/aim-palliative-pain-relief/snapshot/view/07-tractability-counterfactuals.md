# Tractability & Counterfactuals

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Tractability & Counterfactuals"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall"
[3] A="Probabilty of success"
[4] A="Chance of reaching at-scale delivery" | C="Subjective estimation" | E="%"
    F  entered values: F=0.5  fmt 0%
[6] A="Time to scale, etc."
[7] C="Calculation" | E="%"
    A  ="Total probability change happens within "&F9&" years"   <- as written in A7  (pattern 1 of 2 in this row)
        values: A=Total probability change happens within …
    F  =1-(1-$F$8)^F9   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.2262190625
[8] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | B="Assuming 5% given policy is the first step in the sequencing of the ToC" | C="Subjective estimation" | E="%"
    F  entered values: F=0.05  fmt 0%
[9] A="Number of years to reach at-scale delivery/policy implementation" | B="HLI (2023): "The median success of these organisations seemed to occur after about a decade of work" PPSG IPPFs usually ran for 2 years, with some extending to 4 years." | C="Calculation" | D="HLI + PPSG" | E="Year"
    F  =ROUNDDOWN(AVERAGE(10,2,4),0)   <- as written in F9  fmt #,##0.00
        values: F=5
```
