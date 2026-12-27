# Insecticide Content Comparison

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Comparison of insecticide loss in CTNs vs. LLINs in Uganda"
[3] A="CTNs"
[4] A="Deltamethrin residual (% of original dose), 6 mos" | C="Reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/."
    B  entered values: B=0.1  fmt 0.00%
[5] A="Alphacypermethrin residual (% of original dose), 6 mos" | C="Reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/."
    B  entered values: B=0.57  fmt 0.00%
[6] A="Average insecticide residual in CTNs after 6 mos"
    B  =average(B4:B5)   <- as written in B6  fmt 0.00%
        values: B=0.335
[7] A="Average insecticide residual experienced during each coverage year" | C="Average of fully treated net and residual at 6 mos. Assumes nets are re-treated every 6 mos per trial protocols"
    B  =average(1,B6)   <- as written in B7  fmt 0.00%
        values: B=0.6675
[9] A="LLINs"
[10] A="Insecticide residual (% of original dose) in LLINs, 12 mos" | C="Rough average across brands reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/."
    B  entered values: B=0.75  fmt 0.00%
[11] A="Insecticide residual (% of original dose) in LLINs, 24 mos" | C="Rough average across brands reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/."
    B  entered values: B=0.5  fmt 0.00%
[12] A="Insecticide residual (% of original dose) in LLINs, 36 mos" | C="Rough average across brands reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/, taking into account that fewer brands were measured at this point and the ones that are censored were previously trending lower."
    B  entered values: B=0.3  fmt 0.00%
[14] A="Average insecticide residual experienced during coverage year 1" | C="Average of fully treated net and residual at 12 mos to obtain rough estimate of mid-year residual."
    B  =average(1,B10)   <- as written in B14  fmt 0.00%
        values: B=0.875
[15] A="Average insecticide residual experienced during coverage year 2" | C="Average of residual at 12 mos and residual at 24 mos to obtain rough estimate of mid-year residual."
    B  =average(B10,B11)   <- as written in B15  fmt 0.00%
        values: B=0.625
[16] A="Average insecticide residual experienced during coverage year 3" | C="Average of residual at 24 mos and residual at 36 mos to obtain rough estimate of mid-year residual."
    B  =average(B11,B12)   <- as written in B16  fmt 0.00%
        values: B=0.4
[18] A="Comparison"
[19] A="Average insecticide residual over 36 mos, LLINs"
    B  =average(B14:B16)   <- as written in B19  fmt 0.00%
        values: B=0.6333333333
[20] A="Average insecticide residual over 24 mos, CTNs"
    B  =B7   <- as written in B20  fmt 0.00%
        values: B=0.6675
[21] A="% Difference of LLIN from CTN"
    B  =(B19-B20)/B20   <- as written in B21  fmt 0.00%
        values: B=-0.05118601748
```
