# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Inputs" | F="unit" | G="type" | H="Overall" | J="Source" | K="GW analysis and discussion"
[2] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)"
    F:H  ='Main calcs'!F93   <- as written in F2
        values: F=xcash, G=calc, H=1
[3] A="Costs"
[5] C="GiveWell costs"
[6] E="Grant size" [note] | F="$" | G="input" | J="Arbitrary value"
    H  entered values: H=1000000  fmt "$"#,##0
[8] C="Cost breakdown"
[9] E="Proportion of total costs transferred to households" [note] | F="%" | G="input" | J="GW analysis" | K="GW's analysis of GiveDirectly financial summary through February 2018"
    H  entered values: H=0.83  fmt 0%
[11] A="Outputs"
[13] C="Size of cash transfer per person"
[14] E="Size of cash transfer per household" [note] | F="$" | G="input" | J="GiveDirectly" | K="GW's review of GiveDirectly"
    H  entered values: H=1000  fmt "$"#,##0
[15] E="People per household" [note] | F="#" | G="input" | J="GW analysis" | K="GW's analysis of household size"
    H  entered values: H=4.7
[17] A="Outcomes"
[19] C="Baseline consumption"
[20] E="Baseline annual consumption per capita" [note] | F="nom. $" | G="input" | J="GW analysis" | K="GW's 2016 cost-effectiveness analysis, sheet "Parameters""
    H  entered values: H=285.92  fmt "$"#,##0
[22] C="Investment returns"
[23] E="Percentage of transfers invested" [note] | F="%" | G="input" | J="Haushofer & Shapiro 2013"
    H  entered values: H=0.39  fmt 0%
[24] E="Return on investment" [note] | F="%" | G="input" | J="GW guesstimate" | K="GW's report on cash transfers"
    H  entered values: H=0.1  fmt 0%
[25] E="Years of investment benefits" [note] | F="#" | G="input" | J="GW guesstimate"
    H  entered values: H=10
[26] E="Discount rate for future benefits" | F="%" | G="input" | J="GW analysis" | K="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0%
[27] E="Percent of investment returned when benefits end" [note] | F="%" | G="input" | J="GW guesstimate"
    H  entered values: H=0.2  fmt 0%
[29] C="Total present value of cash transfers"
[30] E="Discount to the benefits of cash from potential negative spillover effects on consumption" [note] | F="%" | G="input" | J="GW guesstimate" | K="GW's write-up on the magnitude of negative spillovers"
    H  entered values: H=-0.05  fmt 0%
[32] A="Value of outcomes"
[34] C="Value of outcomes"
[35] E="Value assigned to doubling consumption for one person for one year" | F="UoV" | G="input" | J="GW value judgment" | K="GW's moral weights and discount rate"
    H  entered values: H=1  fmt 0.0
[36] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | J="GW value judgment" | K="GW's moral weights and discount rate"
    H  =H35/ln(2)   <- as written in H36  fmt 0.0
        values: H=1.442695041
[38] A="Adjustments"
[40] C="Supplemental charity-level adjustments"
[41] D="Risk of wastage"
[42] E="Double treatment" [note] | F="%" | G="input" | J="GW guestimate"
    H  entered values: H=0  fmt 0%
[43] E="Ineffective goods" [note] | F="%" | G="input" | J="GW guestimate"
    H  entered values: H=0  fmt 0%
[44] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | J="GW guestimate"
    H  entered values: H=-0.03  fmt 0%
[45] D="Quality of monitoring and evaluation"
[46] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | J="GW guestimate"
    H  entered values: H=0  fmt 0%
[47] E="False monitoring results" [note] | F="%" | G="input" | J="GW guestimate"
    H  entered values: H=0  fmt 0%
[48] D="Confidence in funds being used for intended purpose"
[49] E="Change of priorities" [note] | F="%" | G="input" | J="GW guestimate"
    H  entered values: H=0  fmt 0%
[50] E="Non-funding bottlenecks" [note] | F="%" | G="input" | J="GW guestimate"
    H  entered values: H=0  fmt 0%
[51] E="Within-org fungibility" [note] | F="%" | G="input" | J="GW guestimate"
    H  entered values: H=-0.05  fmt 0%
[53] C="Supplemental intervention-level adjustments"
[54] E="Changes in purchasing power parity (PPP) and exchange rates" | F="%" | G="input" | J="GW guestimate" | K="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.07  fmt 0%
[55] E="Developmental effects" | F="%" | G="input" | J="GW guestimate" | K="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[56] E="Reduced morbidity" | F="%" | G="input" | J="GW guestimate" | K="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.04  fmt 0%
[57] E="Child mortality effects" | F="%" | G="input" | J="GW guestimate" | K="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.04  fmt 0%
```
