# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Calculations"
[2] A="Probability of success"
[3] A="Source" | B="Org" | C="Probability of success" | D="Weighting" | E="Notes"
[4] A="Case study analysis in main report (see section "Can we effectively advocate for this intervention?")" | B="Bloomberg Initiative (tobacco tax)" | E="Focused just on the countries that have passed tobacco taxation laws specifically"
    C  =12/110   <- as written in C4  fmt 0.00%
        values: C=0.1090909091
    D  entered values: D=0.5  fmt 0.00%
[5] B="Bloomberg Initiative (MPOWER)" | E="Focused on countries that have passed any tobacco control law"
    C  =59/110   <- as written in C5  fmt 0.00%
        values: C=0.5363636364
    D  entered values: D=0.1  fmt 0.00%
[6] B="World Bank"
    C  =20/49   <- as written in C6  fmt 0.00%
        values: C=0.4081632653
    D  entered values: D=0.4  fmt 0.00%
[7] B="Bill and Melinda Gates Foundation" | C:D="N/A" | E="Incomplete information to estimate success rate"
[8]
    C  =(C4*D4)+(C5*D5)+(C6*D6)   <- as written in C8  fmt 0.00%
        values: C=0.2714471243
```
