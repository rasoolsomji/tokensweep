# People treated BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter" | B="Best guess" | C="Source" | D="Notes"
[2] A="Under-5 treatment"
[3] A="Size of the grant" | C="Confirmed in conversations with ALIMA (unpublished)"
    B  entered values: B=1900000  fmt 0.00
[4] A="Number of under-5s treated (before adjusting for counterfactual coverage)" | C="Number treated' sheet" | D="This accounts already for double-counting, based conversations with ALIMA."
    B  ='Number treated estimate'!B17   <- as written in B4  fmt 0.00
        values: B=33304.63963
[5] A="Counterfactual mortality for under-5s who are treated, absent treatment (annual)" | C="2020 SMART survey data (unpublished)" | D="This is based on 2020 SMART survey data, which suggests that the under-5MR in the specific Cameroon health regions that ALIMA is operating was around ~3.76%. We are unsure how representative this data is of people seeking care, versus people in the population at large: we subjectively increased this by 10% but are very uncertain."
    B  entered values: B=0.04  fmt 0.00%
[6] A="Mortality reduction yer year, for under-5s treated by program (annual)" | C="GiveWell guesstimate, informed by GW CMAM MAM estimate (40%)" | D="Trying to get at the all-cause mortality reduction. For CMAM MAM, GW previously estimated at -40%. For CMAM SAM, -70%. We're not aware of other all cause-mortality estimates (and bear in mind many children probbaly get treated for multiple conditions) quite uncertain here"
    B  entered values: B=0.4  fmt 0.00%
[7] A="Estimated number of deaths among under-5s who would be treated, absent treatmet" | C="Calc"
    B  =B4*B5   <- as written in B7  fmt 0.00
        values: B=1332.185585
[8] A="Estimated number of deaths averted among under-5s by receiving treatment" | C="Calc"
    B  =B7*B6   <- as written in B8  fmt 0.00
        values: B=532.874234
[9] A="Adjustment for some under-5s being treated in the absence of the program" | C="GiveWell guesstimate" | D="This is trying to capture the people who are treated by ALIMA, who (without the program) would still have been able to get treatment elsewhere. We're very uncertain about this; some peopke will pay for treatment, but this is a population that we assume has a low counterfactual coverage rate"
    B  entered values: B=-0.33  fmt 0%
[10] A="Adjustment for unmodeled downsides" | C="GiveWell guesstimate" | D="This is a conservative adjustment to account for the fact that this is an intervention we have very little experience with. Given that, we believe there's unusually high potential for something unexpected to go wrong meaning that fewer people are treated, e.g. RUTF supply cut off or similar that createss implementation issues."
    B  entered values: B=-0.2  fmt 0%
[11] A="Adjusted number of deaths averted among under-5s by receiving treatment" | C="Calc"
    B  =B8*(100%+B9)*(100%+B10)   <- as written in B11  fmt 0.00
        values: B=285.6205894
[12] A="Cost per under-5 death averted" | C="Calc"
    B  =B3/B11   <- as written in B12  fmt 0.00
        values: B=6652.181497
[13] A="Value of averting the death of a child under 5" | C="GiveWell's moral weights"
    B  entered values: B=116  fmt 0.00
[14] A="Totals units of value from averting under-5 mortality" | C="Calc"
    B  =B13*B11   <- as written in B14  fmt 0.00
        values: B=33131.98837
[15] A="Units of value per dollar spent on ALIMA's program, from reduction in under-5 mortality" | C="Calc"
    B  =B14/B3   <- as written in B15  fmt 0.00
        values: B=0.01743788862
[16] A="Units of value per dollar donated to GiveWell's benchmark" | C="GiveWell's cost-effectiveness benchmark"
    B  entered values: B=0.003  fmt 0.000
[17] A="Cost-effectiveness of ALIMA's program in multiples of GiveWell's benchmark, from reduction in under-5 mortality" | C="Calc"
    B  =B15/B16   <- as written in B17  fmt 0.00
        values: B=5.812629539
[19] A="Over-5 treatment"
[20] A="Size of the grant" | C="Confirmed in conversations with ALIMA (unpublished)"
    B  entered values: B=1900000  fmt 0.00
[21] A="Number of over-5s treated" | C="Number treated' sheet" | D="This accounts already for double-counting, based conversations with ALIMA."
    B  ='Number treated estimate'!B18   <- as written in B21  fmt 0.00
        values: B=31566.67538
[22] A="Counterfactual mortality for people who are treated (annual)" | C="Cameroon mortality estimate from OWID Baseline ALIMA data (unpublished)" | D="Cameroon crude death rate (annual) is ~0.7%. Really roughly, we guess that being in a conflict affected area and seeking treatment increases this 2x. We sense checked this really roughly using some baseline data from ALIMA - data from other regions suggested a crude death rate of around 1-2% (but this is for population as whole, not those being treated). E.g. the crude death rate was around 0.3-0.…"
    B  entered values: B=0.014  fmt 0.0%
[23] A="Mortality reduction yer year, for people treated by program (annual)" | C="GiveWell guesstimate" | D="This is across a bunch of programs (ACTs, malnutrition treatment, antibiotics, assisted deliveries, etc). Our guesstimate- they reduce risk of mortality (for people targeted) by ~40%. I'm really unsure here, hence higher upper bound."
    B  entered values: B=0.4  fmt 0.00%
[24] A="Estimated number of deaths among over-5s who would be treated, absent treatmet" | C="Calc"
    B  =B21*B22   <- as written in B24  fmt 0.00
        values: B=441.9334553
[25] A="Estimated number of deaths averted among under-5s by receiving treatment" | C="Calc"
    B  =B24*B23   <- as written in B25  fmt 0.00
        values: B=176.7733821
[26] A="Adjustment for some under-5s being treated in the absence of the program" | C="GiveWell guesstimate" | D="This is trying to capture the people who are treated by ALIMA, who (without the program) would still have been able to get treatment elsewhere. We're very uncertain about this estimate."
    B  entered values: B=-0.33  fmt 0%
[27] A="Adjustment for unmodeled downsides" | D="This is trying to capture the people who are treated by ALIMA, who (without the program) would still have been able to get treatment elsewhere. We're very uncertain about this; some peopke will pay for treatment, but this is a population that we assume has a low counterfactual coverage rate"
    B  entered values: B=-0.2  fmt 0%
[28] A="Sense check: proportion of under-5's served who are treated (adjusted)" | D="This is a conservative adjustment to account for the fact that this is an intervention we have very little experience with. Given that, we believe there's unusually high potential for something unexpected to go wrong meaning that fewer people are treated, e.g. RUTF supply cut off or similar that createss implementation issues."
    B  =(B4*(100%+B26)*(100%+B27))/'Population level BOTEC'!B6   <- as written in B28  fmt 0.00%
        values: B=0.2246151222
[29] A="Adjusted number of deaths averted among over-5s by receiving treatment" | C="Calc"
    B  =B25*(100%+B26)+(100%+B27)   <- as written in B29  fmt 0.00
        values: B=119.238166
[30] A="Cost per over-5 death averted" | C="Calc"
    B  =B20/B29   <- as written in B30  fmt 0.00
        values: B=15934.49534
[31] A="Value of averting the death of a person over 5" | C="GiveWell's moral weights" | D="73 for adult, 116 for <5 from GW moral weights; I (conservatively, and super roughly) assumed most patients are adults but this could be very wrong, given program's focus on under-5s and pregnant women"
    B  entered values: B=73  fmt 0.00
[32] A="Totals units of value from averting over-5 mortality" | C="Calc"
    B  =B31*B29   <- as written in B32  fmt 0.00
        values: B=8704.386119
[33] A="Units of value per dollar spent on ALIMA's program, from reductions in over-5 mortality" | C="Calc"
    B  =B32/B20   <- as written in B33  fmt 0.000
        values: B=0.004581255852
[34] A="Units of value per dollar donated to GiveWell's benchmark" | C="GiveWell's cost-effectiveness benchmark"
    B  entered values: B=0.003  fmt 0.000
[35] A="Cost-effectiveness of ALIMA's program in multiples of GiveWell's benchmark" | C="Calc"
    B  =B33/B34   <- as written in B35  fmt 0.00
        values: B=1.527085284
[37] A="Overall cost-effectiveness (including benefits to under- and over-5s"
    B  =B17+B35   <- as written in B37  fmt 0.00
        values: B=7.339714823
[39] A="Proportion benefits from under-5s"
    B  =B17/B37   <- as written in B39  fmt 0.00%
        values: B=0.7919421502
[40] A="Proportion benefits from over-5s"
    B  =B35/B37   <- as written in B40  fmt 0.00%
        values: B=0.2080578498
```
