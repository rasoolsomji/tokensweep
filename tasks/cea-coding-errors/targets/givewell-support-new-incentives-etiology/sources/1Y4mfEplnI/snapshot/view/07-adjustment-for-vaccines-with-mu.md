# Adjustment for vaccines with mu

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="3 doses"
[2] B="Parameter" | C="Notes"
[3] A="pp increase in probability receiving 1, 2 or 3 (any penta)" | C="Comes from moving from either (i) 0 to 1 doses, (ii) 0 to 2 doses, (iii) 0 to 3 doses" [note]
    B  entered values: B=0.21  fmt #,##0.00
[4] A="pp increase in probability receiving penta 2" | C="Comes from moving from either (ii) 0 to 2 doses, (iv) 1 to 2 doses, (v) 1 to 3 doses, or (iii) 0 to 3 doses" [note]
    B  entered values: B=0.27  fmt #,##0.00
[5] A="pp increase in probability receiving penta 3" | C="Comes from moving from either (iii) 0 to 3 doses, (v) 1 to 3 doses, or (vi) 2 to 3 doses" [note]
    B  entered values: B=0.27  fmt #,##0.00
[6] A="pp increase from 0 to 1 doses" | C="Guess"
    B  entered values: B=0.12
[7] A="pp increase from 0 to 2 doses" | C="Guess"
    B  entered values: B=0.06
[8] A="pp increase from 0 to 3 doses" | C="Calculation"
    B  =B3-B7-B6   <- as written in B8  fmt 0.00
        values: B=0.03
[9] A="pp increase from 1 to 3 doses" | C="Guess"
    B  entered values: B=0.06  fmt 0.00
[10] A="pp increase from 2 to 3 doses" | C="Calculation"
    B  =B5-B8-B9   <- as written in B10  fmt 0.00
        values: B=0.18
[11] A="pp increase from 1 to 2 doses" | C="Calculation"
    B  =B4-B7-B9-B8   <- as written in B11  fmt 0.00
        values: B=0.12
[12] A="% of efficacy from moving from 0 to 1 doses" | C="Speculative" [note]
    B  entered values: B=0.4  fmt 0%
[13] A="% of efficacy from moving from 0 to 2 doses" | C="Speculative" [note]
    B  entered values: B=0.95  fmt 0%
[14] A="% of efficacy from moving from 0 to 3 doses" | C="Given"
    B  entered values: B=1  fmt 0%
[15] A="% of efficacy from moving from 1 to 3 doses" | C="Calculation"
    B  =B14-B12   <- as written in B15  fmt 0%
        values: B=0.6
[16] A="% of efficacy from moving from 2 to 3 doses" | C="Calculation"
    B  =B14-B13   <- as written in B16  fmt 0%
        values: B=0.05
[17] A="% of efficacy from moving from 1 to 2 doses" | C="Calculation"
    B  =B14-B12-B16   <- as written in B17  fmt 0%
        values: B=0.55
[18] A="Weighted average" | C="Calculation"
    B  =sumproduct(B6:B11,B12:B17)   <- as written in B18  fmt 0.00
        values: B=0.246
[19] A="Adjustment relative to "any" effect" | C="Calculation"
    B  =B18/B3   <- as written in B19  fmt 0.00
        values: B=1.171428571
[21] A="Checks"
[22] A="pp increase in probability receiving 1, 2 or 3 (any penta)"
    B  =if(B3=B6+B7+B8,"All good", "Error")   <- as written in B22
        values: B=All good
[23] A="pp increase in probability receiving penta 2"
    B  =if(B4=B7+B11+B9+B8,"All good", "Error")   <- as written in B23
        values: B=All good
[24] A="pp increase in probability receiving penta 3"
    B  =if(B5=B8+B9+B10,"All good", "Error")   <- as written in B24
        values: B=All good
[27] A="2 doses"
[28] B="Parameter" | C="Notes"
[29] A="pp increase in probability receiving 1, 2 or 3 (any penta)" | C="Comes from moving from either (i) 0 or 1 doses or (ii) 0 to 2 doses" [note]
    B  entered values: B=0.21  fmt #,##0.00
[30] A="pp increase in probability receiving penta 2" | C="Comes from moving from either (ii) 0 to 2 doses or (iii) 1 to 2 doses" [note]
    B  entered values: B=0.27  fmt #,##0.00
[31] A="pp increase from 0 to 1 doses" | C="Guess (use same as above)"
    B  =B6   <- as written in B31  fmt 0.00
        values: B=0.12
[32] A="pp increase from 0 to 2 doses" | C="Calculation"
    B  =B29-B31   <- as written in B32  fmt #,##0.00
        values: B=0.09
[33] A="pp increase from 1 to 2 doses" | C="Calculation"
    B  =B30-B32   <- as written in B33  fmt #,##0.00
        values: B=0.18
[34] A="% of efficacy from moving from 0 to 1 doses" | C="Speculative" [note]
    B  =average(B12:B13)   <- as written in B34  fmt 0%
        values: B=0.675
[35] A="% of efficacy from moving from 0 to 2 doses" | C="Guess"
    B  entered values: B=1  fmt 0%
[36] A="% of efficacy from moving from 1 to 2 doses" | C="Guess"
    B  =B35-B34   <- as written in B36  fmt 0%
        values: B=0.325
[37] A="Weighted average" | C="Calculation"
    B  =sumproduct(B31:B33,B34:B36)   <- as written in B37  fmt 0.00
        values: B=0.2295
[38] A="Adjustment relative to "any" effect" | C="Calculation"
    B  =B37/B29   <- as written in B38  fmt 0.00
        values: B=1.092857143
[40] A="Check"
[41] A="pp increase in probability receiving 1, 2 or 3 (any penta)"
    B  =if(B29=B31+B32,"All good","Error")   <- as written in B41
        values: B=All good
[42] A="pp increase in probability receiving penta 2"
    B  =if(B30=B32+B33,"All good","Error")   <- as written in B42
        values: B=All good
```
