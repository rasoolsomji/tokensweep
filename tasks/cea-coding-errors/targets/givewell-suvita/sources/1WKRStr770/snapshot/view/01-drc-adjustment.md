# DRC adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="DRC Net Durability Adjustment based on Adjusted AMF PDM Results"
[2] B="Input" | C="Notes"
[3] A="DRC-specific net survival"
[4] A="Estimated percent of nets present in household, 9 month DRC PDM" [note] | C="Reflects attrition results from AMF's PDM of net distribution in Equateur province, DRC, adjusted for risks of bias in the survey"
    B  entered values: B=0.73  fmt 0%
[5] A="Estimated additional percent of nets that are worn out, 9 month DRC PDM" | C="Reflects attrition results from AMF's PDM of net distribution in Equateur province, DRC, adjusted for risks of bias in the survey"
    B  ='AMF condition data'!B3   <- as written in B5  fmt 0.00%
        values: B=0.03325655172
[6] A="Estimated aggregate net survival in DRC, 9 months post-distribution" | C="Calculation"
    B  =B4-B5   <- as written in B6  fmt 0%
        values: B=0.6967434483
[8] A="Comparison to GiveWell reference net"
[9] A="Average aggregate net survival for PermaNet 2.0 (multiple countries), 9 months" | C="Estimated as midpoint of 6 and 12 mos results because no measurements occurred at 9 mos"
    B  ='Reference Net Data'!B17   <- as written in B9  fmt 0.00
        values: B=0.826875
[10] A="Percent difference of DRC nets from our standard net survival model at 9 months, AMF survey" | C="Calculation"
    B  =(B6-B9)/B9   <- as written in B10  fmt 0%
        values: B=-0.157377538
[11] A="Percent difference of DRC nets from our standard net survival model at 12 months, PMI survey" | C="Calculation based on field data"
    B  ='DRC PMI survey comparison'!B19   <- as written in B11  fmt 0%
        values: B=-0.07565286312
[12] A="Weight on AMF PDM result" | C="Assumption"
    B  entered values: B=0.5  fmt 0%
[13] A="Weighted percent difference of DRC nets from our standard net survival model during year 1" | C="Calculation"
    B  =B10*B12+(1-B12)*B11   <- as written in B13  fmt 0%
        values: B=-0.1165152006
[15] A="Adjustment for survival differences more than 9 months post distribution"
[16] A="Percent difference of DRC nets from our standard net survival model, 24 mos post-distribution" | C="Based on a different PMI survey of net survival in DRC with longer follow-up. This survey shows evidence that the survival difference between nets in DRC and nets in our standard model grows over time."
    B  ='DRC PMI survey comparison'!C19   <- as written in B16  fmt 0%
        values: B=-0.2299621463
[17] A="Percent difference of DRC nets from our standard net survival model, 36 mos post-distribution" | C="Based on a different PMI survey of net survival in DRC with longer follow-up. This survey shows evidence that the survival difference between nets in DRC and nets in our standard model grows over time."
    B  ='DRC PMI survey comparison'!D19   <- as written in B17  fmt 0%
        values: B=-0.4637991532
[18] A="Expected reduction in survival difference for current and future distributions in DRC" | C="An assumption. We believe that net distributions in DRC may have improved over time, leading to better net survival."
    B  entered values: B=0.3  fmt 0%
[20] A="Adjusted difference from our standard net survival model, 24 mos post-distribution"
    B  =B16*(1-B18)   <- as written in B20  fmt 0%
        values: B=-0.1609735024
[21] A="Adjusted difference from our standard net survival model, 36 mos post-distribution"
    B  =B17*(1-B18)   <- as written in B21  fmt 0%
        values: B=-0.3246594072
[23] A="Weight on first year survival results" [note]
    B  =mround('PermaNet 2.0 annual coverage ye'!B14,0.05)   <- as written in B23  fmt 0%
        values: B=0.45
[24] A="Weight on second year survival results" [note]
    B  =mround('PermaNet 2.0 annual coverage ye'!B15,0.05)   <- as written in B24  fmt 0%
        values: B=0.35
[25] A="Weight on third year survival results" [note]
    B  =mround('PermaNet 2.0 annual coverage ye'!B16,0.05)   <- as written in B25  fmt 0%
        values: B=0.2
[27] A="Final DRC survival adjustment over a 36-month distribution"
    B  =B13*B23+B20*B24+B21*B25   <- as written in B27  fmt 0.0%
        values: B=-0.1737044475
```
