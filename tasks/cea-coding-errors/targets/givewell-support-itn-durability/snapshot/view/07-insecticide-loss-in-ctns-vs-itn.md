# Insecticide loss in CTNs vs ITN

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Comparison of insecticide loss in CTNs vs. LLINs in Uganda"
[3] A="CTNs" | B="type" | C="value" | D="source"
[4] A="Deltamethrin residual (% of original dose), 6 mos" | B="input" | D="Reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/."
    C  entered values: C=0.1  fmt 0.0%
[5] A="Alphacypermethrin residual (% of original dose), 6 mos" | B="input" | D="Reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/."
    C  entered values: C=0.57  fmt 0.0%
[6] A="Average insecticide residual in CTNs after 6 mos" | B="calc"
    C  =average(C4:C5)   <- as written in C6  fmt 0.0%
        values: C=0.335
[7] A="Average insecticide residual experienced during each coverage year" | B="calc" | D="Average of fully treated net and residual at 6 mos. Assumes nets are re-treated every 6 mos per trial protocols"
    C  =average(1,C6)   <- as written in C7  fmt 0.00%
        values: C=0.6675
[9] A="LLINs"
[10] A="Insecticide residual (% of original dose) in LLINs, 12 mos" | B="input" | D="Rough average across brands reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/."
    C  entered values: C=0.75  fmt 0.0%
[11] A="Insecticide residual (% of original dose) in LLINs, 24 mos" | B="input" | D="Rough average across brands reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/."
    C  entered values: C=0.5  fmt 0.0%
[12] A="Insecticide residual (% of original dose) in LLINs, 36 mos" | B="input" | D="Rough average across brands reading off Figure 2 in https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3212829/, taking into account that fewer brands were measured at this point and the ones that are censored were previously trending lower."
    C  entered values: C=0.3  fmt 0.0%
[14] A="Average insecticide residual experienced during coverage year 1" | B="calc" | D="Average of fully treated net and residual at 12 mos to obtain rough estimate of mid-year residual."
    C  =average(1,C10)   <- as written in C14  fmt 0.0%
        values: C=0.875
[15] A="Average insecticide residual experienced during coverage year 2" | B="calc" | D="Average of residual at 12 mos and residual at 24 mos to obtain rough estimate of mid-year residual."
    C  =average(C10,C11)   <- as written in C15  fmt 0.0%
        values: C=0.625
[16] A="Average insecticide residual experienced during coverage year 3" | B="calc" | D="Average of residual at 24 mos and residual at 36 mos to obtain rough estimate of mid-year residual."
    C  =average(C11,C12)   <- as written in C16  fmt 0.0%
        values: C=0.4
```
