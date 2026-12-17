# Post-Program Simple BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="Post-Program Adjustment"
[2] C="unit" | D="type" | E="Niger"
[3] B="Original cost-effectiveness estimate:"
    E  ='Post-Program BOTEC'!N3   <- as written in E3  fmt #,##0.0
        values: E=8.8
[4] A="Program implementation period"
[6] B="Hypothetical program duration, given current estimates of cost-effectiveness" | C="years" | D="input"
    E  ='Post-Program BOTEC'!N7   <- as written in E6  fmt #,##0
        values: E=3
[7] B="Number of children enrolled by New Incentives (hypothetical $1 million grant each year)" | C="#" | D="input"
    E  ='Post-Program BOTEC'!N8   <- as written in E7  fmt #,##0
        values: E=164721.2177
[8] B="Number of children counterfactually vaccinated by New Incentives" | C="#" | D="input"
    E  ='Post-Program BOTEC'!N9   <- as written in E8  fmt #,##0
        values: E=26073.68814
[10] A="Post-program effects"
[12] B="Counterfactual coverage for post-program children (year of hypothetical program exit)" | C="%" | D="input"
    E  ='Post-Program BOTEC'!N14   <- as written in E12  fmt 0%
        values: E=0.648025
[13] B="Reduction in vaccination rates caused by withdrawal of incentives for first sibling born post-program" | C="%" | D="input"
    E  ='Post-Program BOTEC'!F25   <- as written in E13  fmt 0%
        values: E=0.02820735332
[15] B="% of children enrolled who will have at least 1 sibling who needs to be vaccinated post-program" | C="%" | D="input"
    E  ='Post-Program BOTEC'!N22   <- as written in E15  fmt 0%
        values: E=0.9
[16] B="Children counterfactually not vaccinated as a result of program withdrawal (1st subsequent child)" | C="#" | D="calc"
    E  =E7*E12*E13*E15   <- as written in E16  fmt #,##0
        values: E=2709.855622
[17] B="% of children enrolled who will have at least 2 siblings who need to be vaccinated post-program" | C="%" | D="input"
    E  ='Post-Program BOTEC'!N34   <- as written in E17  fmt 0%
        values: E=0.75
[18] B="Children counterfactually not vaccinated as a result of program withdrawal (2nd subsequent child)" | C="#" | D="calc"
    E  =$E7*E17*E$12*E$13*50%   <- as written in E18  fmt #,##0
        values: E=1129.106509
[19] B="Total siblings counterfactually not vaccinated" | C="#" | D="calc"
    E  =SUM(E16,E18)   <- as written in E19  fmt #,##0
        values: E=3838.962131
[21] A="Adjustment factor"
[22] B="Siblings counterfactually not vaccinated as a % of children counterfactually vaccinated" | C="%" | D="calc"
    E  =E19/E8   <- as written in E22  fmt 0%
        values: E=0.1472351019
```
