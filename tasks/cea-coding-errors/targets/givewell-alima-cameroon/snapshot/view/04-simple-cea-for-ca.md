# Simple CEA for CA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[4] A="Simple CEA" | D="Best guess" | E="25th - 75th percentile" | F="CE over this range"
[5] B="Grant"
[6] C="Total cost"
    D  entered values: D=1900000  fmt "$"#,##0
[7] C="Cost per person reached"
    D  =D6/SUM('Consultation type BOTEC'!B3:B15)   <- as written in D7  fmt "$"#,##0
        values: D=29.28875421
[9] B="Benefits to children under 5"
[10] C="Mortality effects"
[11] C="Number of children under 5 treated" | E="15000 - 41000" | F="4x - 9x"
    D  =sum('Consultation type BOTEC'!B3:B10)   <- as written in D11  fmt #,##0
        values: D=33304.63963
[12] C="Average mortality rate, across conditions (including direct + indirect effects from conditions treated by ALIMA)" | E="1% - 7%" | F="4x - 22x"
    D  =average('Consultation type BOTEC'!D3:D10)   <- as written in D12  fmt 0%
        values: D=0.0280625
[13] C="Average reduction in mortality reduction from treatment" | E="25% - 65%" | F="5x - 11x"
    D  =AVERAGE('Consultation type BOTEC'!E3:E15)   <- as written in D13  fmt 0%
        values: D=0.4630769231
[14] C="Estimated deaths of children under 5 averted"
    D  =D11*D12*D13   <- as written in D14  fmt #,##0
        values: D=432.7969943
[15] C="Moral value of averting the death of a child under 5"
    D  entered values: D=119  fmt #,##0
[16] C="Units of value from mortality effect for children under 5"
    D  =D15*D14   <- as written in D16  fmt #,##0
        values: D=51502.84232
[18] C="Developmental effects"
[19] C="Size of the developmental effect, as a proportion of the mortality effect"
    D  ='Consultation type BOTEC'!B32   <- as written in D19  fmt 0%
        values: D=0.189666418
[20] C="Units of value from under 5 mortality and developmental effects"
    D  =D16*(100%+D19)   <- as written in D20  fmt #,##0
        values: D=61271.20194
[22] B="Benefits to people over 5"
[23] C="Mortality effects"
[24] C="People over 5 treated" | E="16000 - 43000" | F="7x - 8x"
    D  =sum('Consultation type BOTEC'!B11:B15)   <- as written in D24  fmt #,##0
        values: D=31566.67538
[25] C="Average mortality rate across conditions (including direct + indirect effects from conditions treated by ALIMA)" | E="0.4% - 1.5%" | F="7x - 9x"
    D  =AVERAGE('Consultation type BOTEC'!D10:D15)   <- as written in D25  fmt 0%
        values: D=0.007866666667
[26] C="Average reduction in mortality from treatment" | E="20% - 65%" | F="7x - 8x"
    D  =average('Consultation type BOTEC'!E10:E15)   <- as written in D26  fmt 0%
        values: D=0.42
[27] C="Estimated deaths of people over 5 averted"
    D  =D24*D25*D26   <- as written in D27  fmt #,##0
        values: D=104.2962954
[28] C="Moral value of averting the death of a person over 5"
    D  entered values: D=73  fmt #,##0
[29] C="Units of value from mortality effect for people over 5"
    D  =D27*D28   <- as written in D29  fmt #,##0
        values: D=7613.629567
[31] B="Adjustments"
[32] C="Discount: Counterfactual healthcare coverage" | E="-55% , -20%" | F="5x - 9x"
    D  entered values: D=-0.3  fmt 0%
[33] C="Discount: Saving same lives each year"
    D  entered values: D=-0.1  fmt 0%
[34] C="Discount: Risk of implementation issues" | E="-30%, 0%" | F="7x - 10x"
    D  entered values: D=-0.2  fmt 0%
[35] C="Discount: Some consultations won't result in treatment"
    D  entered values: D=-0.05  fmt 0%
[36] C="Adjustment: Some children benefit from multiple treatment" | E="35%, 0%" | F="6x - 8x"
    D  =0.25   <- as written in D36  fmt 0%
        values: D=0.25
[37] C="Adjustment: Health sensitisation, vaccine catch up"
    D  entered values: D=0.1  fmt 0%
[39] B="Final cost-effectiveness estimate"
[40] C="Final cost-effectiveness estimate in multiples of GiveWell's benchmark" [note]
    D  =((D20+D29)*(100%+D32)*(100%+D33)*(100%+D34)*(100%+D35)*(100%+D36)*(100%+D37)/D6)/0.003   <- as written in D40  fmt #,##0
        values: D=7.956198039
[41] C="% mortality coming through under-5's"
    D  =('Consultation type BOTEC'!B35+'Consultation type BOTEC'!B36)/sum('Consultation type BOTEC'!B35:B37)   <- as written in D41  fmt 0%
        values: D=0.9279999663
[42] C="% mortality effect through malaria"
    D  =('Consultation type BOTEC'!H3+'Consultation type BOTEC'!H11)/SUM('Consultation type BOTEC'!H3:H15)   <- as written in D42  fmt 0%
        values: D=0.1059730607
[43] C="% mortality effect through CMAM"
    D  ='Consultation type BOTEC'!H7/SUM('Consultation type BOTEC'!H3:H15)   <- as written in D43  fmt 0%
        values: D=0.7162991203
```
