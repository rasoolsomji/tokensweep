# Bleakley OLS vs. IV results com

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Bleakley Table 1 IV vs OLS effect sizes" [note]
[3] A="Malaria Mortality (Fraction of Total), 1890" | C="Malaria Ecology (Hong)"
[4] A="Dependent Variable:"
[5] A="Occupational Income Score" | B="X" | D="X"
[6] A="Duncan’s Socioeconomic Index" | C="X" | E="X"
[7] A="Additional Controls:" | B="Panel A: Alternative Control Sets"
[8] A="Basic Specification Only" | B="0.112 *** (0.039)" | C="0.134 ** (0.065)" | D="0.236 *** (0.032)" | E="0.219 *** (0.053)"
[10] A="Instrumental Variables:" | B="Panel B: Estimates using Two-Stage Least Squares"
[11] A="The Other Malaria Proxy" | B="0.142 *** (0.054)" | C="0.175 ** (0.088)" | D="0.207 *** (0.060)" | E="0.244 ** (0.106)"
[13] A="Average of occupational income score OLS results"
    B  =average(0.112,0.236)   <- as written in B13
        values: B=0.174
[14] A="Average of occupational income score IV results"
    B  =average(0.142,0.207)   <- as written in B14
        values: B=0.1745
[15] A="IV is how much higher than OLS for OIS?"
    B  =B14/B13-1   <- as written in B15  fmt 0.00%
        values: B=0.002873563218
[17] A="Average of Duncan's index OLS results"
    B  =average(0.134,0.219)   <- as written in B17
        values: B=0.1765
[18] A="Average of Duncan's index IV results"
    B  =average(0.175,0.244)   <- as written in B18
        values: B=0.2095
[19] A="IV is how much higher than OLS for Duncan's index?"
    B  =B18/B17-1   <- as written in B19  fmt 0%
        values: B=0.1869688385
[21] A="IV is how much higher than OLS, average of economic indicators?"
    B  =average(B15,B19)   <- as written in B21  fmt 0.00%
        values: B=0.09492120087
```
