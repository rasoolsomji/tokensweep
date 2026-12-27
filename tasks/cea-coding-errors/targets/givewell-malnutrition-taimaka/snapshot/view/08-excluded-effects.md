# Excluded effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adjustments for excluded effects" | B="Nigeria, Gombe state"
[2] A="Treatment costs averted from lower risk among complicated SAM cases" [note]
    B  entered values: B=0.03  fmt 0%
[3] A="Malnutrition morbidity" [note]
    B  =9%*'Main CEA'!B42   <- as written in B3  fmt 0%
        values: B=0.0585
[4] A="Investment of income increases" [note]
    B  =5%*'Main CEA'!B42   <- as written in B4  fmt 0%
        values: B=0.0325
[5] A="Drug resistance"
    B  entered values: B=0  fmt 0%
[6] A="Morbidity due to increased risk of becoming overweight or obese from antibiotic and RUTF exposure" [note]
    B  entered values: B=-0.02  fmt 0%
[7] A="Benefits of malnutrition treatment not captured in historical analysis" [note]
    B  entered values: B=0.05  fmt 0%
[8] A="Adjustment for infant deaths" [note]
    B  entered values: B=0.001404266272  fmt 0.0%
[9] A="Total adjustment factor for excluded effects"
    B  =sum(1,B2:B8)   <- as written in B9  fmt 0%
        values: B=1.152404266
```
