# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Input name" | B="Value" | C="Explanation"
[2] A="Discount rate" | C="This is the discount rate per year."
    B  entered values: B=0.035  fmt 0.00
[3] A="Age-weight parameter beta" | C="This parameter defines the age-weighting. 0.04 is parameter for 'standard' age weights, which imply that the middle of life is more valuable than early childhood or older age. 0.00 gives uniform age weights, implying that all years are equally valuable. For more information on possible age weights, see the table below, and pages 401-403 in Lopez et al. 2006."
    B  entered values: B=0.04
[4] A="Age-weight constant C" | C="This is a constant that helps to scale the age weights. It was originally chosen to ensure that total global DALYs remain the same with or without age-weighting." [note]
    B  =VLOOKUP(B3,A8:B14,2)   <- as written in B4
        values: B=0.1658
[5] A="Age-weight modulation constant K" | C="This is equal to 1 if some non-uniform age-weighting system is in use, and equal to 0 if not. This is for the purpose of the equation calculating YLL."
    B  =IF(B3>0, 1, 0)   <- as written in B5
        values: B=1
[8] A="Age-weight parameter beta" | B="Age-weight constant C" | C="Maximum age weight" | D="Age of maximum age weight" | E="Age range for which age weight is >1"
[9] D="all equal" | E="none. All years = 1"
    A:C  entered values: A=0, B=0, C=1
[10] E="27.2–83.1"
    A:D  entered values: A=0.02, B=0.0634, C=1.17, D=50
[11] E="14.9–63.0"
    A:D  entered values: A=0.03, B=0.1051, C=1.29, D=33.3
[12] E="8.4–54.2"
    A:D  entered values: A=0.04, B=0.1658, C=1.52, D=25
[13] E="5.2–50.7"
    A:D  entered values: A=0.05, B=0.2487, C=1.83, D=20
[14] E="3.5–46.9"
    A:D  entered values: A=0.06, B=0.356, C=2.18, D=16.7
```
