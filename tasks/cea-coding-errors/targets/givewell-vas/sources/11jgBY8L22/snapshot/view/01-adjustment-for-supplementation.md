# Adjustment for supplementation 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[2] A="Slope for relationship between supplementation interval and mortality RR in VAS trials (log scale)" | C="See the "Mortality trials" sheet of our meta-regression here."
    B  entered values: B=0.0776861  fmt 0.00
[3] A="Y-intercept for relationship between supplementation interval and mortality RR in VAS trials (log scale)" | C="See the "Mortality trials" sheet of our meta-regression here."
    B  entered values: B=-0.563695  fmt 0.00
[4] A="Weighted average supplementation frequency, trials included in GiveWell's meta-analysis (months)" | C="See "Supplementation interval" tab"
    B  ='Supplementation interval'!C17   <- as written in B4  fmt 0.00
        values: B=4.962752221
[5] A="Supplementation frequency of the intervention (months)" | C="Source: Helen Keller International" [note]
    B  entered values: B=6
[6] A="RR for mortality with VAS, trial supplementation interval (ln RR)" | C="Calc"
    B  =B2*B4+B3   <- as written in B6  fmt #,##0.00
        values: B=-0.1781581347
[7] A="RR for mortality with VAS, intervention supplementation interval (ln RR)" | C="Calc"
    B  =B2*B5+B3   <- as written in B7  fmt #,##0.00
        values: B=-0.0975784
[8] A="RR for mortality with VAS, trial supplementation interval (RR)" | C="Calc"
    B  =EXP(B6)   <- as written in B8  fmt 0.00
        values: B=0.8368100843
[9] A="RR for mortality with VAS, intervention supplementation interval (RR)" | C="Calc"
    B  =EXP(B7)   <- as written in B9  fmt 0.00
        values: B=0.9070312275
[10] A="Implied adjustment" | C="Calc"
    B  =((1-B9)-(1-B8))/(1-B8)   <- as written in B10  fmt 0%
        values: B=-0.4303032016
[11] A="Estimated RR for six month duration" | C="Calc"
    B  =-(1-(B4/B5))   <- as written in B11  fmt 0%
        values: B=-0.1728746298
[12] A="Implied adjustment" | C="Calc"
    B  =MAX(B10,B11)   <- as written in B12  fmt 0%
        values: B=-0.1728746298
```
