# Non-Bayesian effect size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="AG" | C="JH" | D="SC" | E="SH" | F="Mean" [note]
    A  =hyperlink("https://link.springer.com/content/pdf/10.1007/s00213-019-05249-5.pdf","Probability distribution of effect size as a fraction of the reported effect size in Mithoefer et al. 2019")   <- as written in A1  fmt 0.00
        values: A=Probability distribution of effect size …
[2] A="0-25%"
    B  entered values: B=0.42  fmt 0.00
    C  entered values: C=0.61  fmt 0%
    D:E  entered values: D=0.65, E=0.38
    F  =average(B2:E2)   <- as written in F2  fmt 0.000
        values: F=0.515
[3] A="25%-50%"
    B  entered values: B=0.34  fmt 0.00
    C  entered values: C=0.35  fmt 0%
    D:E  entered values: D=0.25, E=0.32
    F  =average(B3:E3)   <- as written in F3  fmt 0.000
        values: F=0.315
[4] A="50%-75%"
    B  entered values: B=0.18  fmt 0.00
    C  entered values: C=0.03  fmt 0%
    D:E  entered values: D=0.07, E=0.2
    F  =average(B4:E4)   <- as written in F4  fmt 0.000
        values: F=0.12
[5] A="75%-100%"
    B  entered values: B=0.06  fmt 0.00
    C  entered values: C=0.01  fmt 0%
    D:E  entered values: D=0.03, E=0.1
    F  =average(B5:E5)   <- as written in F5  fmt 0.000
        values: F=0.05
[6] A="Approximate mean" [note]
    B:F  =1/8*B2+3/8*B3+5/8*B4+7/8*B5   <- as written in B6  fmt 0.000
        values: B=0.345, C=0.235, D=0.245, E=0.38, F=0.30125
[8] A="Mithoefer et al. 2019 effect size" | B="Estimated effect size" [note] | C="Estimated probability of effect >= 0.3" | D="Estimated effect size conditional on effect >= 0.3" | E="Estimated 90% CI LB effect size, given effect >= 0.3" | F="Estimated 90% CI UB effect size, given effect >= 0.3"
[9]
    A:F  entered values: A=0.8, B=0.232, C=0.302, D=0.458, E=0.307, F=0.732  fmt 0.00
```
