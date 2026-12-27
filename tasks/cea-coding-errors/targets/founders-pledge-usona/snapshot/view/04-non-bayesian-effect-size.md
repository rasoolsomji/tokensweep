# Non-Bayesian effect size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Probability distribution of effect size as a fraction of the reported effect size in Goldberg et al. 2020" [note] | B="AG" | C="JH" | D="SC" | E="SH" | F="Mean" [note]
[2] A="0-25%"
    B  entered values: B=0.45  fmt 0.00
    C  entered values: C=0.65  fmt #,##0.00
    D:E  entered values: D=0.65, E=0.45
    F  =AVERAGE(B2:E2)   <- as written in F2  fmt 0.000
        values: F=0.55
[3] A="25%-50%"
    B  entered values: B=0.36  fmt 0.00
    C  entered values: C=0.3  fmt #,##0.00
    D:E  entered values: D=0.25, E=0.35
    F  =AVERAGE(B3:E3)   <- as written in F3  fmt 0.000
        values: F=0.315
[4] A="50%-75%"
    B  entered values: B=0.14  fmt 0.00
    C  entered values: C=0.04  fmt #,##0.00
    D:E  entered values: D=0.07, E=0.15
    F  =AVERAGE(B4:E4)   <- as written in F4  fmt 0.000
        values: F=0.1
[5] A="75%-100%"
    B  entered values: B=0.05  fmt 0.00
    C  entered values: C=0.01  fmt #,##0.00
    D:E  entered values: D=0.03, E=0.05
    F  =AVERAGE(B5:E5)   <- as written in F5  fmt 0.000
        values: F=0.035
[6] A="Approximate mean" [note]
    B:F  =1/8*B2+3/8*B3+5/8*B4+7/8*B5   <- as written in B6  fmt 0.000
        values: B=0.3225, C=0.2275, D=0.245, E=0.325, F=0.28
[8] A="Goldberg et al. 2019 effect size" | B="Estimated effect size" [note] | C="Estimated probability of effect >= 0.3" | D="Estimated effect size conditional on effect >= 0.3" | E="Estimated 90% CI LB effect size, given effect >= 0.3" | F="Estimated 90% CI UB effect size, given effect >= 0.3"
[9]
    A:F  entered values: A=0.83, B=0.222, C=0.281, D=0.45, E=0.309, F=0.764  fmt 0.00
```
