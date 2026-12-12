# Main calcs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Estimated long-run income effects from averting childhood malaria"
[3] C="Bleakley 2010 Results"
[4] D="Occupational income score" [note] | E="Duncan's index" [note] | F="Average" [note] | G="Explanation"
[5] C="Percentage increase in income in the United States from eradicating malaria throughout childhood" [note] | G="Headline Bleakley results for U.S. malaria eradication campaigns"
    D:E  entered values: D=0.14, E=0.18  fmt 0.0%
    F  =average(D5:E5)   <- as written in F5  fmt 0.0%
        values: F=0.16
[6] C="Years in childhood (assumed years of malaria averted to get full income effect)" | G="GiveWell's assumption"
    D:E  entered values: D=15, E=15
[7] C="Percentage increase in income in the United States from eradicating malaria for one year during childhood" [note] | G="Calculation: pooled annual treatment effect in Bleakley"
    D:E  =D5/D6   <- as written in D7  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.009333333333, E=0.012
    F  =average(D7:E7)   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.01066666667
[8] C="Maximum pre-intervention U.S. annual malaria mortality per 10,000 people (rough estimate), Maxcy 1923" [note] | G="This section calculates pre-intervention malaria burden to scale benefits. We track maximum rather than mean burden because Bleakley compares post-eradication economic outcomes in the most vs. least malarious areas at baseline."
    D:E  entered values: D=17.8, E=17.8
[9] C="U.S. historical malaria case fatality rate (rough estimate), Maxcy 1923" [note]
    D:E  entered values: D=0.005, E=0.005
[10] C="Approx. pre-intervention malaria incidence in the United States per 10,000 people"
    D:E  =D8/D9   <- as written in D10  fmt #,##0
        values: D=3560, E=3560
[11] C="Estimated maximum pre-intervention malaria incidence rate, entire population" | G="Calculation: decrease in population malaria incidence necessary to produce the income effect found in Bleakley"
    D:E  =D10/10000   <- as written in D11  fmt 0.0%
        values: D=0.356, E=0.356
[12] C="Estimated ratio of under-5 malaria incidence to malaria incidence at all ages" [note] | G="Assumption to convert population incidence to incidence in childhood. We expect malaria incidence to generally be higher in children than adults."
    D:E  entered values: D=2, E=2  fmt #,##0.0
[13] C="Estimated ratio of malaria incidence for ages 5-14 to malaria incidence at all ages" [note] | G="Assumption to convert population incidence to incidence in childhood. We expect malaria incidence to generally be higher in children than adults."
    D:E  entered values: D=1, E=1  fmt #,##0.0
[14] C="Proportion of children 0-14 who are under 5 at time of malaria eradication" [note] | G="Input based on historical data"
    D:E  entered values: D=0.35, E=0.35  fmt 0.0%
[15] C="Estimated ratio of malaria for ages 0-14 to malaria incidence at all ages" | G="Calculation: multiplier to convert overall incidence to incidence in childhood"
    D:E  =D14*D12+(1-D14)*D13   <- as written in D15  fmt 0.0%
        values: D=1.35, E=1.35
[16] C="Estimated maximum counterfactual malaria incidence rate, children ages 0-14" [note] | G="Calculation: decrease in childhood malaria incidence to produce the income effect found in Bleakley"
    D:E  =D11*D15   <- as written in D16  fmt 0.0%
        values: D=0.4806, E=0.4806
[18] C="Percentage increase in income per malaria case averted between ages 0 and 14 (pre-adjustments)" | G="Calculation: the expected Bleakley income effect size for children who avoided malaria as a result of malaria eradication. We net out children who would not have gotten malaria in the Bleakley counterfactual to calculate development benefits based on malaria cases averted in modern contexts in our cost-effectiveness analyses."
    D:E  =D7/D16   <- as written in D18  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.01942016923, E=0.02496878901
    F  =average(D18:E18)   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.02219447912
[20] C="Cutler et al. 2010 Results"
[21] D="Min" | E="Max" | F="Average" [note] | G="Notes"
[23] C="Rise in expenditure from 10 percentage point decrease in malaria incidence throughout childhood" [note] | G="Headline Cutler results for malaria eradication campaigns in India"
    D:E  entered values: D=0.015, E=0.068  fmt 0.00%
    F  =average(D23:E23)   <- as written in F23  fmt 0.00%
        values: F=0.0415
[24] C="Years in childhood (assumed years of malaria averted to get full income effect)" | G="GiveWell's assumption"
    D:E  entered values: D=15, E=15
[25] C="Percentage increase in income from eradicating malaria for one year during childhood" [note] | G="Calculation: pooled annual treatment effect in Cutler"
    D:E  =D23/D24   <- as written in D25  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.001, E=0.004533333333
    F  =average(D25:E25)   <- as written in F25  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.002766666667
[26] C="Corresponding percentage point decrease in malaria incidence, entire population (used to scale benefits)" [note] | G="Cutler's effect size is scaled to a 10% decrease in malaria incidence for the entire population. We need to re-scale Cutler's benefits by this amount of malaria averted for use in GiveWell's cost-effectiveness analyses."
    D:E  entered values: D=0.1, E=0.1  fmt 0%
[27] C="Estimated ratio of malaria for ages 0-14 to malaria incidence at all ages" [note] | G="Multiplier to convert overall incidence to incidence in childhood. This assumption is the same as for Bleakley."
    D:E  =D15   <- as written in D27  fmt 0%
        values: D=1.35, E=1.35
[28] C="Estimated reduction in malaria incidence for ages 0-14 to generate consumption effect" | G="Calculation: translating population incidence averted to incidence averted in childhood."
    D:E  =D26*D27   <- as written in D28  fmt 0%
        values: D=0.135, E=0.135
[29] C="Percentage increase in consumption expenditure per malaria case averted during childhood (pre-adjustments)" | G="Calculation: the expected Cutler consumption effect size for children who avoided malaria as a result of malaria eradication. We need to net out children who would not have gotten malaria in the Cutler counterfactual to calculate development benefits based on malaria cases averted in modern contexts in our cost-effectiveness analyses."
    D:E  =D25/D28   <- as written in D29  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.007407407407, E=0.03358024691
    F  =average(D29:E29)   <- as written in F29  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.02049382716
[31] C="Cutler average effect size relative to Bleakley"
    D  =(F29-F18)/F18   <- as written in D31  fmt 0%
        values: D=-0.076625
[33] C="Weighted average results and comparison with current nets CEA"
[34] C="Annual percentage increase in income per unit prevalence reduction in current CEA (pre-adjustments)"
    D  entered values: D=0.023  fmt 0.00%
[35] C="Weight on Bleakley" [note]
    D  entered values: D=0.6  fmt 0%
[36] C="Weight on Cutler"
    D  =1-D35   <- as written in D36  fmt 0%
        values: D=0.4
[37] C="Percentage increase in annual income per malaria case averted between ages 0 and 14 (pre-adjustments)"
    D  =D35*F18+D36*F29   <- as written in D37  fmt 0.00%
        values: D=0.02151421834
[38] C="Additional replicability adjustment for the relationship between malaria and income" [note]
    D  =0.4*0.75-1   <- as written in D38  fmt 0%
        values: D=-0.7
[39] C="External validity adjustment for less malaria prevalence averted in current vs. historical settings" [note]
    D  entered values: D=-0.1  fmt 0%
[40] C="Adjusted percentage increase in annual income per malaria case averted between ages 0 and 14 (for nets)"
    D  =D37*(1+D38)*(1+D39)   <- as written in D40  fmt 0.0%
        values: D=0.005808838951
[42] C="Weighted average results to use in the SMC CEA"
[43] C="Adjusted percentage increase in annual income per malaria case averted between ages 0 and 14 (for SMC)" [note]
    D  =D37*(1+D38)   <- as written in D43  fmt 0.0%
        values: D=0.006454265501
```
