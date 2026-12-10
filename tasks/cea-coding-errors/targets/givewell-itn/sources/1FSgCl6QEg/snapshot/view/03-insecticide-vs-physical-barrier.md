# Insecticide vs Physical Barrier

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Protection from Insecticide vs. Physical Barrier"
[2] C="Notes"
[3] A="Proportion of net protection due to physical barrier in trials" | C="From GiveWell's insecticide resistance adjustment"
    B  entered values: B=0.27  fmt 0.00%
[4] A="Proportion of net protection due to insecticide in trials" | C="Calculation"
    B  =1-B3   <- as written in B4  fmt 0.00%
        values: B=0.73
[5] A="Current insecticidal effectiveness relative to effectiveness in trials" | C="Average across countries based on relative mosquito mortality from GiveWell's insecticide resistance adjustment (see here)."
    B  =B13   <- as written in B5  fmt 0%
        values: B=0.5777777778
[6] A="Current percentage points of protective value from insecticide" | C="Calculation"
    B  =B4*B5   <- as written in B6  fmt 0%
        values: B=0.4217777778
[7] A="Protective efficacy of a net today relative to in trials (accounting for insecticide resistance)" | C="Calculation"
    B  =B6+B3   <- as written in B7  fmt 0%
        values: B=0.6917777778
[9] A="Percentage attributable to the physical barrier" | C="Calculation"
    B  =B3/B7   <- as written in B9  fmt 0.0%
        values: B=0.3902987472
[12] B="Overall average" | C="DRC" | D="Ghana" | E="Malawi" | F="PNG" | G="Togo" | H="Uganda" | I="Zambia" | J="Guinea" | K="Nigeria"
[13] A="Mosquito mortality in 2019 (assumed 100% at the time of bednet RCTs)" [note]
    B  =average(C13:K13)   <- as written in B13  fmt 0%
        values: B=0.5777777778
    C:K  entered values: C=0.75, D=0.44, E=0.52, F=1, G=0.3, H=0.48, I=0.55, J=0.42, K=0.74  fmt 0%
```
