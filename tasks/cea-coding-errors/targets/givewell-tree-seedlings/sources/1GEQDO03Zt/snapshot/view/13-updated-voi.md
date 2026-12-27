# Updated VOI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What this is: Rough BOTEC to estimate value of M&E grant. Note that this does not include the direct benefits of programming provided during the RCT (i.e. consumption gains due to trees given out during the RCT period), but does include the costs of that programming. Including those benefits would increase cost-effectiveness."
[3] B="Value" | C="Notes"
[4] A="Study cost" | C="*For the high-level budget breakdown, see p. 39 table 12.1 "Consolidated budget," Laterite, "Evaluation of the One Acre Fund Rwanda tree program impact: Technical proposal prepared for One Acre Fund," 2022. *Note that the $5,000 “COVID Contingency” line item in table 12.2 (p.41) "Indicative Laterite budget" was removed from the budget."
    B  =1333388   <- as written in B4  fmt "$"#,##0
        values: B=1333388
[6] A="Basic parameters"
[7] A="How many years would we fund 1AF's programs if they met our bar for cost-effectiveness?" | C="Typical parameter"
    B  entered values: B=10  fmt #,##0
[8] A="Cost-effectiveness of counterfactual program instead of 1AF's program over this time period (x cash)" | C="Guess" [note]
    B  entered values: B=10  fmt #,##0.0
[9] A="Discount rate" | C="This assumes that cost effectiveness of opportunities decays over 10-year period. Using similar value to other value of information BOTECs. The value here is subjective. This could also incorporate probability of fundamental changes that render the program ineffective (i.e., temporal uncertainty)."
    B  entered values: B=0.05  fmt 0%
[10] A="Units of value per dollar on unconditional cash transfers" | C="From GiveDirectly tab of GiveWell's cost-effectiveness model" [note]
    B  entered values: B=0.00335
[12] A="Scenario 0: No evaluation"
[13] A="Annual funding to 1AF in this scenario (millions)" | C="Assumption. If we didn't fund the evaluation, we would fund the gap that we currently believe would be over 10x at scale. (Rwanda and Burundi)"
    B  =sum('Program costs and room for more'!C5,'Program costs and room for more'!C4)*1000000   <- as written in B13  fmt "$"#,##0
        values: B=5017977.044
[14] A="Cost-effectiveness of funding to 1AF in this scenario (x cash)" | C="This is our current best guess of the cost-effectiveness of 1AF gaps above 10x at scale"
    B  =AVERAGE.WEIGHTED('Program costs and room for more'!B4:B5,'Program costs and room for more'!C4:C5)   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  fmt 0.0
        values: B=10.2920673
[16] A="Scenario 1: Evaluation results provide a negative update on cost-effectiveness"
[17] A="Probability of this scenario" | C="Guess - I subjectively assume a positive / negative / no update are equally likely."
    B  =1/3   <- as written in B17  fmt 0%
        values: B=0.3333333333
[18] A="Annual funding to 1AF in this scenario (millions)" | C="Assume that with a negative update to our estimate of cost-effectiveness, no program would be above our bar"
    B  entered values: B=0  fmt "$"#,##0
[19] A="Cost-effectiveness of funding we allocate away from 1AF in this scenario (x cash)" | C="Guess - Assume that with a positive update, CE is 15% lower than the weighted average of our best guess at scale"
    B  =AVERAGE.WEIGHTED('Program costs and room for more'!B3:B5,'Program costs and room for more'!C3:C5)*(1-0.15)   <- Google-only formula recovered from the export wrapper, as in B19; the stored result is all the export keeps  fmt 0.0
        values: B=8.204989435
[20] A="Increase in units of value per year from evaluation in this scenario" | C="The increase in units of value for this scenario comes from reallocating funding away from 1AF’s program and toward counterfactual funding opportunities."
    B  =(B13-B18)*(B8-B19)*B10   <- as written in B20  fmt #,##0
        values: B=30174.52807
[22] A="Scenario 2: Evaluation results provide a positive update on cost-effectiveness"
[23] A="Probability of this scenario" | C="Guess - I subjectively assume a positive / negative / no update are equally likely."
    B  =1/3   <- as written in B23  fmt 0%
        values: B=0.3333333333
[24] A="Annual funding to 1AF in this scenario (millions)" | C="Guess - Assume that Kenya, Burundi and Rwanda are all above 10x and we fund them at scale with a positive update" [note]
    B  =sum('Program costs and room for more'!C3:C5)*1000000   <- as written in B24  fmt "$"#,##0
        values: B=10708077.15
[25] A="Cost-effectiveness of funding to 1AF in this scenario (x cash)" | C="Guess - Assume that with a positive update, CE is 15% higher than the weighted average of our best guess at scale"
    B  =AVERAGE.WEIGHTED('Program costs and room for more'!B3:B5,'Program costs and room for more'!C3:C5)*1.15   <- Google-only formula recovered from the export wrapper, as in B25; the stored result is all the export keeps  fmt #,##0.0
        values: B=11.10086806
[26] A="Increase in units of value per year from evaluation in this scenario" | C="The increase in units of value from this scenario comes from reallocating funding toward 1AF’s program and away from counterfactual funding opportunities."
    B  =(B24-B13)*(B25-B8)*B10   <- as written in B26  fmt #,##0
        values: B=20984.56568
[28] A="Scenario 3: Evaluation results do not provide an update on CE"
[29] A="Probability of this scenario" | C="Calculation"
    B  =1-sum(B23,B17)   <- as written in B29  fmt 0%
        values: B=0.3333333333
[30] A="Annual funding to 1AF in this scenario (millions)" | C="If the evaluation provides no update on cost-effectiveness, we would not change the amount we recommend to 1AF since there would be no change in the gaps that are above the bar."
    B  =sum('Program costs and room for more'!C4:C5)*1000000   <- as written in B30  fmt "$"#,##0
        values: B=5017977.044
[31] A="Cost-effectiveness of funding to 1AF in this scenario (x cash)" | C="This is the cost-effectiveness we would expect for 1AF gaps we would recommend funding, conditional on getting no update."
    B  =AVERAGE.WEIGHTED('Program costs and room for more'!B4:B5,'Program costs and room for more'!C4:C5)   <- Google-only formula recovered from the export wrapper, as in B31; the stored result is all the export keeps  fmt #,##0.0
        values: B=10.2920673
[32] A="Increase in units of value per year from evaluation in this scenario" | C="In this scenario, the increase in units of value comes purely from the benefit of the evaluation increasing cost-effectiveness."
    B  =(B30-B13)*(B31-B8)*B10   <- as written in B32  fmt #,##0
        values: B=0
[34] A="Expected increase in units of value per year from evaluation" | C="Calculation"
    B  =B17*B20+B23*B26+B29*B32   <- as written in B34  fmt #,##0
        values: B=17053.03125
[35] A="Present value units of value total from evaluation" | C="Calculation"
    B  =pv(B9,B7,-B34)   <- as written in B35  fmt #,##0
        values: B=131678.987
[37] A="Risk that we learn this is above/below our bar and are wrong" | C="Subjective guess to address a concern that could arise as in the following scenario: * Suppose we could fund a study of VAS that leads us to conclude it’s 50% as effective and causes us to not recommend a few countries where our best guess falls below 10x (or whatever our bar is). * But it’s possible the study is wrong (statistical noise, whatever), and it’s actually only 25% less effective and we…"
    B  entered values: B=-0.2  fmt 0%
[38] A="Risk that pilot/study is funded without us in a few years" | C="We typically begin with an adjustment of 10%. I adjust this downward because I think GiveWell is the most likely consumer of the particular information we're seeking."
    B  entered values: B=-0.05  fmt 0%
[39] A="Benefit from influencing other funders/value to broader research community" | C="While we typically adjust for this factor, we think the value of the particular evidence we're funding to the external community is likley to be minimal."
    B  entered values: B=0  fmt 0%
[40] A="Downside adjustment" | C="Calculation"
    B  =sum(B37:B39)   <- as written in B40  fmt 0%
        values: B=-0.25
[42] A="Total units of value"
    B  =B35*(1+B40)   <- as written in B42  fmt #,##0
        values: B=98759.24029
[43] A="Units of value per dollar spent"
    B  =B42/B4   <- as written in B43  fmt #,##0.0
        values: B=0.07406639349
[44] A="CE of RCT"
    B  =B43/B10   <- as written in B44  fmt 0.0
        values: B=22.10937119
[46] A="Illustrative intraorg funging adjustment"
[47] A="Chance that 1AF would fund this without us"
    B  entered values: B=0.5  fmt 0%
[48] A="CE of counterfactual 1AF programming" | C="Guess"
    B  entered values: B=2
[50] A="Units of value with funging"
    B  =(B47*B42)+(B48*B4)*B10*B47   <- as written in B50  fmt #,##0.0
        values: B=53846.46994
[51] A="CE of grant with funging, multiples of cash"
    B  =B50/B4/B10   <- as written in B51  fmt #,##0
        values: B=12.0546856
```
