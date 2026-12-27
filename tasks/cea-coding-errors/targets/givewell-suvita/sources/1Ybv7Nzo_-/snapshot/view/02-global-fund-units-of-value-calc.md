# Global Fund units of value calc

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Global Fund units of value (GiveWell cost-effectiveness analysis unit conversion)"
[2] B="Value" | C="Source" | D="Notes"
[3] A="Against Malaria Foundation, overall units of value generated per dollar spent, initial results" | C="2020 GiveWell cost-effectiveness analysis — version 1"
    B  entered values: B=0.0524276989  fmt 0.00
[4] A="Global Fund, weighted average cost-effectiveness relative to AMF"
    B  ='Result cost-effectiveness of GF'!B14   <- as written in B4  fmt 0%
        values: B=0.384
[5] A="Global Fund, units of value generated per dollar spent" | C="Calculation"
    B  =B3*B4   <- as written in B5  fmt 0.00
        values: B=0.02013223638
```
