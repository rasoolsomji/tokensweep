# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This document is based on GW's modeling of ALIMA's combined protocol CMAM program in Niger and Nigeria. The original model is available here, and our internal working copy is here."
[2] A="Where possible, I have taken inputs from GW's model and applied them here. I chose to do so by copying/pasting numbers, rather than formulas, in order to avoid unpredictable cascading changes we do not understand and get a better feel for the model ourselves."
[3] A="GW only models 6-59 months patients. To match them, I have essentially ignored <6 months patients in our program (excluding them from age %s, etc.). This is on the logic that we could stop treating them if we later discovered they were dragging down CE (though my expectation is that they would probably improve CE)."
[4] A="Things I am most concerned about currently (see comment)"
[6] A="Updates since Q1 2024 v2 model:"
[7] A="(1) Changed costing to remove overhead vs. non-overhead distinction"
[9] A="General Inputs" | D="Used on another sheet?" | E="Notes" | F="Unfortunately inputs section is currently non-exhaustive. There are model inputs that are not listed here (e.g., program data on other sheets)."
[10] A="Key"
[11] A="Came from GW CEA" | L="Overall Cost Effectiveness"
[12] A="Came from Taimaka program data"
    L  =B169   <- as written in L12  fmt 0.0
        values: L=18.21639685
[13] A="Came from Taimaka research"
[14] A="Calculation"
[15] L="In multiples of GiveDirectly"
[16] A="Age at admission breakdown" | E="I'm excluding U6 months cases b/c GW does. For simplicity, just excluding them from modeling for now."
[17] A="6-11 months" | E="Mortality + treatment sheet"
    B  entered values: B=0.3649  fmt 0.00%
    D  entered values: D=TRUE
[18] A="12-23 months" | E="Mortality + treatment sheet"
    B  entered values: B=0.4766  fmt 0.00%
    D  entered values: D=TRUE
[19] A="24-35 months" | E="Mortality + treatment sheet"
    B  entered values: B=0.1283  fmt 0.00%
    D  entered values: D=TRUE
[20] A="36-47 months" | E="Mortality + treatment sheet"
    B  entered values: B=0.0204  fmt 0.00%
    D  entered values: D=TRUE
[21] A="48-59 months" | E="Mortality + treatment sheet"
    B  entered values: B=0.0098  fmt 0.00%
    D  entered values: D=TRUE
[23] A="Moral Weights"
[24] A="Value of saving a life - post-neonatal (1 - 11 months)"
    B,D  entered values: B=101, D=FALSE
[25] A="Value of saving a life - 12-59 months" | E="GW calls this category 1 to 4 years, but then lumps in kids up to 59 months in it. I guess they count first year of life as "0 years" and so 4 is really 5?"
    B,D  entered values: B=127, D=FALSE
[26] A="Avg. value of saving a life for a child receiving treatment" | E="GW calculation."
    B  =B24*B17+(1-B17)*B25   <- as written in B26  fmt 0.0
        values: B=117.5126
    D  entered values: D=FALSE
[28] A="Units of value treated from development effects per treatment-year from SMC"
    B,D  entered values: B=0.08, D=FALSE
[29] A="Development effects of malnutrition treatment as a percentage of development effects for SMC"
    B  entered values: B=1.71  fmt 0%
    D  entered values: D=FALSE
[30] A="Units of value from development effects of malnutrition treatment" | E="GW calculation."
    B  =B28*B29   <- as written in B30  fmt 0.00
        values: B=0.1368
    D  entered values: D=FALSE
[32] A="Costs"
[33] A="Cost per child treated, all inclusive" | C="w/o RUTF is... (illustrative only)" | E="Based on proposal bugdet for GiveWell, which is in turn based on our 2023 + 2024 costing"
    B  entered values: B=87.86  fmt "$"#,##0.00
    D  =B33-28.19   <- as written in D33  fmt "$"#,##0.00
        values: D=59.67
[35] A="Subjective Inputs"
[36] A="Which ceiling analysis values should be used?" | B="GiveWell" | E="Incorporating our data into the ceiling analysis reduces the downward adjustment from the analysis relative to the value used by GW in their analysis of ALIMA. But our coverage/prevalence data, which factors into the ceiling analysis, is somewhat crude."
[37] A="Should treatment effects be estimated according to Taimaka program data, or GiveWell's estimates?" | B="GiveWell" | E="Our WHZ improvements are substantially higher than what GW models for, but our method of turning those improvements into risk ratio estimates is also somewhat crude."
[38] A="Should government treatment quality be estimated based on Taimaka's knowledge of Gombe, or using GiveWell estimates?" | B="GiveWell"
[40] A="Mortality Reductions"
[41] A="Without treatment"
[42] A="Annual all-cause mortality rate, children 6-59 months, untreated MAM, initial estimate" | E="See calculations in 'Mortality + Treatment (Scratch)' sheet."
    B  entered values: B=0.1021976875  fmt 0.00%
[43] A="Annual all-cause mortality rate, children 6-59 months, untreated SAM, initial estimate" | E="See calculations in 'Mortality + Treatment (Scratch)' sheet."
    B  entered values: B=0.2676406653  fmt 0.00%
[44] A="Plausibility adjustment from ceiling analysis" | E="See calculations from 'Mortality Ceiling Analysis (Scratch)' sheet. I then add in the same 90% discount for Nigeria that GW does in their sheet. I am unsure of this is warranted in our case, need to finish effect size check."
    B  =if(B36 = "Taimaka", 48%*90%, 41%*90%)   <- as written in B44  fmt 0.00%
        values: B=0.369
[46] A="Annual all-cause mortality rate, children 6-59 months, untreated MAM,adjusted"
    B  =B42*B$44   <- as written in B46  fmt 0.00%
        values: B=0.03771094671
[47] A="Annual all-cause mortality rate, children 6-59 months, untreated SAM, adjusted"
    B  =B43*B$44   <- as written in B47  fmt 0.00%
        values: B=0.09875940551
[49] A="Mortality risk reduction from government malnutrition treatment"
[50] A="Relative risk of mortality with MAM treatment" | E="From Roodman's constructed risk ratios, see table 10 of his paper."
    B  =1/1.67   <- as written in B50  fmt 0.00
        values: B=0.5988023952
[51] A="Relative risk of mortality with SAM treatment" | E="From Roodman's constructed risk ratios, see table 10 of his paper."
    B  =1/2.78   <- as written in B51  fmt 0.00
        values: B=0.3597122302
[52] A="Percentage point reduction in annual mortality among all treated children with MAM, initial estimate" | E="Calculation from GW."
    B  =B46*(1-B50)   <- as written in B52  fmt 0.00%
        values: B=0.01512954149
[53] A="Percentage point reduction in annual mortality among all treated children with SAM, initial estimate" | E="Calculation from GW."
    B  =B47*(1-B51)   <- as written in B53  fmt 0.00%
        values: B=0.0632344395
[54] A="Adjustment for Gombe state government treatment quality, SAM"
    B  =if(B38 = "Taimaka", 0.28/0.7, 1)   <- as written in B54  fmt 0.00
        values: B=1
[55] A="Adjustment for Gombe state government treatment quality, MAM"
    B  =if(B38 = "Taimaka", (0.82/0.7)*B54, 1)   <- as written in B55  fmt 0.00
        values: B=1
[56] A="Percentage point reduction in annual mortality among all treated children with MAM, adjusted"
    B  =B52*B55   <- as written in B56  fmt 0.00%
        values: B=0.01512954149
[57] A="Percentage point reduction in annual mortality among all treated children with SAM, adjusted"
    B  =B53*B54   <- as written in B57  fmt 0.00%
        values: B=0.0632344395
[59] A="Mortality risk reduction from Taimaka malnutrition treatment"
[60] A="Relative risk of mortality with MAM treatment" | E="See 'Mortality + Treatment (Scratch)' sheet."
    B  =if(B37 = "Taimaka", 1/1.65, 1/1.68)   <- as written in B60  fmt 0.00
        values: B=0.5952380952
[61] A="Relative risk of mortality with SAM treatment" | E="See 'Mortality + Treatment (Scratch)' sheet."
    B  =if(B37 = "Taimaka", 1/6, 1/3.36)   <- as written in B61  fmt 0.00
        values: B=0.2976190476
[62] A="Percentage point reduction in annual mortality among all treated children with MAM" | E="I don't make an adjustment here for treatment quality b/c the avg. recovery rate found in GW's estimation spreadsheet is roughly comparable to us. Actually we're way better for MAM, but for simplicity I don't make an adjustment (seems like it would end up being fairly minor in the scheme of things, though our MAM recovery rate is like 10 pp higher)."
    B  =B46*(1-B60)   <- as written in B62  fmt 0.00%
        values: B=0.01526395462
[63] A="Percentage point reduction in annual mortality among all treated children with SAM"
    B  =B47*(1-B61)   <- as written in B63  fmt 0.00%
        values: B=0.0693667253
[65] A="Number of cases receiving treatment b/c of Taimaka's program"
[66] A="MAM cases who would have received no treatment" | E="See 'Mortality and Treatment (scratch)' sheet."
    B  entered values: B=0  fmt 0
[67] A="SAM cases who would have received no treatment" | E="See 'Mortality and Treatment (scratch)' sheet."
    B  entered values: B=24436.50794  fmt 0
[68] A="MAM cases who would have received gov treatment" | E="See 'Mortality and Treatment (scratch)' sheet."
    B  entered values: B=0  fmt 0
[69] A="SAM cases who would have received gov treatment" | E="See 'Mortality and Treatment (scratch)' sheet."
    B  entered values: B=563.4920635  fmt 0
[71] A="Number of children receiving treatment b/c of Taimaka's program"
[72] A="MAM children who would have received no treatment" | E="See 'Mortality and Treatment (scratch)' sheet."
    B  entered values: B=0  fmt 0
[73] A="SAM children who would have received no treatment" | E="See 'Mortality and Treatment (scratch)' sheet."
    B  entered values: B=23214.68254  fmt 0
[74] A="MAM children who would have received gov treatment" | E="See 'Mortality and Treatment (scratch)' sheet."
    B  entered values: B=0  fmt 0
[75] A="SAM children who would have received gov treatment" | E="See 'Mortality and Treatment (scratch)' sheet."
    B  entered values: B=535.3174603  fmt 0
[77] A="Deaths averted"
[78] A="Annual number of MAM deaths averted" | E="Calculation from GW."
    B  =(B72*B62)+(B74*(B62-B56))   <- as written in B78  fmt 0
        values: B=0
[79] A="Annual number of SAM deaths averted" | E="Calculation from GW."
    B  =(B73*B63)+(B75*(B63-B57))   <- as written in B79  fmt 0
        values: B=1613.609226
[80] A="IV/EV adjustment - socioeconomic confounding"
    B  entered values: B=0.8  fmt 0%
[81] A="IV/EV adjustment - treatment in historical cohorts"
    B  entered values: B=1.1  fmt 0%
[82] A="IV/EV adjustment - rough categories"
    B  entered values: B=1.1  fmt 0%
[83] A="IV/EV adjustment - lower SAM recovery rates"
    B  entered values: B=0.93  fmt 0%
[84] A="Total - Internal and external validity adjustments" | E="Calculation from GW."
    B  =product(B80:B83)   <- as written in B84  fmt 0.00%
        values: B=0.90024
[85] A="Annual number of MAM deaths averted, adjusted"
    B  =B$84*B78   <- as written in B85  fmt 0
        values: B=0
[86] A="Annual number of SAM deaths averted, adjusted"
    B  =B$84*B79   <- as written in B86  fmt 0
        values: B=1452.63557
[88] A="Units of value"
[89] A="Annual units of value from mortality reduction" | E="For reference, quick + dirty model has 37,045 units of value (when adjusted for change in # of patients from modeling caseload over 3 years rather than 1 year)."
    B  =B26*sum(B85:B86)   <- as written in B89  fmt #,##0.00
        values: B=170702.9827
[91] A="Development Effects" | E="Notably, effects of deworming are not included at all, which seems wrong."
[92] A="Adjustment for children changing from government treatment to Taimaka treatment" | E="GW calculation."
    B  =(B63-B57)/B63   <- as written in B92  fmt 0%
        values: B=0.08840385319
[93] A="Units of value per child going from no treatment to Taimaka treatment, developmental effects" | E="See moral weights inputs."
    B  =B30   <- as written in B93  fmt 0.00
        values: B=0.1368
[94] A="Units of value per child going from gov treatment to Taimaka treatment, developmental effects" | E="Calculation from GW."
    B  =B93*B92   <- as written in B94  fmt 0.00
        values: B=0.01209364712
[95] A="Total units of value from development effects" | E="Calculation from GW."
    B  =B93*(B72+B73)+B94*(B74+B75)   <- as written in B95  fmt 0.00
        values: B=3182.242512
[96] A="Internal and external validity adjustment" | E="Calculation from GW. Less of an adjustment b/c our ceiling analysis is different b/c includes our data."
    B  =B44*B84   <- as written in B96  fmt 0.00%
        values: B=0.33218856
[97] A="Adjusted total units of value from development effects"
    B  =B95*B96   <- as written in B97  fmt 0.00
        values: B=1057.104558
[99] A="Vaccination Benefits" | E="GW models two kinds of vaccination benefits - (1) kids getting vaccinated who otherwise would not have, and (2) kids getting vaccinated earlier than they otherwise would have (but who would have been vaccinated anyway). Our data on our impact on vaccinations unfortunately isn't great, so I don't feel comfortable modeling both of these. Instead, I model just pathway (1), b/c I think it is very reas…"
[100] A="Benefits in children who would not have been vaccinated in the absence of Taimaka's program"
[101] A="Percentage of total cases who are <24 months old" | E="See inputs."
    B  =B17+B18   <- as written in B101  fmt 0.00%
        values: B=0.8415
[102] A="Percentage point increase in ultimate vaccination rate of cohort (ALIMA 1000 days Niger)" | E="This is the vaccination benefits ALIMA saw in its 1000 days program in Niger. GW scales this to a higher effect size in Nigeria b/c baseline vaccination coverage in Nigeria is lower, but I don't see a principled reason why effect size would be larger as a result, so I don't do this."
    B  entered values: B=0.0491  fmt 0.00%
[103] A="Discount on effect size b/c Taimaka does not implement 1k days-style continuum of care" | E="This effect size is not from ALIMA's pure malnutrition treatment program. It is instead for a focused first 1000 days program, with care beyond just acute malnutrition. They will see the child at more points over the course of first two years of life, in my expectation. Also discounting b/c I think our TOs are not always great about checking vaccinations on follow-ups. Highly uncertain about what …"
    B  entered values: B=0.5  fmt 0%
[104] A="Adjusted effect size, vaccination rate increase"
    B  =B102*B103   <- as written in B104  fmt 0.00%
        values: B=0.02455
[105] A="Number of additional children vaccinated (fully vaccinated equivalents)" | E="GW models all 0-23 months children in Kaita LGA (catchment area) b/c of general ALIMA programming. We provide more targeted services, so I only model kids who receive treatment as potential beneficiaries. Notably I don't make any adjustments for kids who would otherwise receive government treatment. I think this is probably mostly reasonable b/c I'm not sure gov treatment is doing care linkages, b…"
    B  =B104*B101*sum(B72:B75)   <- as written in B105  fmt 0.00
        values: B=490.6470938
[106] A="Number of additional children vaccinated (fully vaccinated equivalents), annualized" | E="GW divides by 2, on the logic that cohort they are analyzing are 0-2 years, and so annual effect is half of that. Maybe makes sense when they are modeling entire catchment area. In our case, only modeling program beneficiaries, and not all 2 year olds are going to be repeat cases of kids we would have gotten as 1 year olds the year before, so dividing by 2 doesn't make sense I don't think. Assume …"
    B  =B105/1.5   <- as written in B106  fmt 0.00
        values: B=327.0980625
[107] A="Units of value per child fully vaccinated equivalent, New Incentives"
    B  entered values: B=4.08
[108] A="Double-counting adjustment for vaccination benefits" | E="See 'Vaccination Benefits (Scratch)' sheet."
    B  entered values: B=0.76825  fmt 0.00%
[109] A="Units of value from additional vaccination" | E="Calculation from GW."
    B  =B108*B107*B106   <- as written in B109  fmt 0.00
        values: B=1025.275793
[110] A="Adjustment for New Incentives presence in Gombe" | E="New Incentives operates in Gombe, and so thus should be getting some credit for these vaccinations as well. Unclear to me how much. Highly uncertain about size of this discount. Could see an argument for putting the discount positive as well, b/c we're linking kids to their program that they wouldn't otherwise receive. Not clear."
    B  entered values: B=0.5  fmt 0%
[111] A="Adjusted total units of value from additional vaccination"
    B  =B109*B110   <- as written in B111  fmt 0.00
        values: B=512.6378965
[113] A="Malaria Treatment Benefits" | E="This section is pretty rough, in GW's own words. They did not prioritize improving b/c accounts for a small portion of total benefits, and so I have not either."
[114] A="Annual malaria mortality rate in children under 5, 2019" | E="From IHME source GW used, but for Gombe"
    B  entered values: B=0.00279  fmt 0.00%
[115] A="Annual expected deaths due to malaria in cohort treated for malnutrition" | E="Calculation from GW."
    B  =B114*sum(B72:B75)   <- as written in B115  fmt 0.00
        values: B=66.2625
[116] A="Percent reduction in probability of malaria death due to test-and-treat for malaria"
    B  entered values: B=0.25  fmt 0%
[117] A="Annual number of malaria deaths averted" | E="Calculation from GW."
    B  =B115*B116   <- as written in B117  fmt 0.00
        values: B=16.565625
[118] A="Annual units of value from malaria testing and treatment" | E="Calculation from GW."
    B  =B117*B26   <- as written in B118  fmt 0.00
        values: B=1946.669664
[120] A="Downside and Excluded Effects Adjustments"
[121] A="Total units of value" | E="Calculation from GW."
    B  =B89+B97+B111+B118   <- as written in B121  fmt #,##0.00
        values: B=174219.3948
[122] A="Downside adjustments" | E="Same as used by GW for ALIMA, have no reason to expect they would analyze us differently. See 'Downside adjustment' sheet of main GW model for details on calculation."
    B  entered values: B=0.8  fmt 0%
[123] A="Excluded effects" | E="Same as used by GW for ALIMA in Nigeria, our programs are substantially similar enough that I would expect these to be the same. They do include a small 0.1% adjustment upwards for mortality averted in <6 months cases. Say this is from an unpublished analysis - would be very interested to see what they were analyzing and why it is so low. See 'Excluded effects' sheet of main GW model for details o…"
    B  entered values: B=1.2  fmt 0%
[124] A="Total units of value after downside / excluded effects"
    B  =B121*B122*B123   <- as written in B124  fmt #,##0.00
        values: B=167250.619
[126] A="Costs"
[127] A="Total program costs"
    B  =B33*sum(B66:B69)   <- as written in B127  fmt "$"#,##0.00
        values: B=2196500
[129] A="Leverage and Funging Adjustments" | E="These are adjustments to account for the counterfactual value of spending that is caused by the presence of the treatment program - both where that money would go if the treatment program did not exist and the value of the spending on the program caused by the program existing"
[130] A="Government cost - per child going from no treatment to Taimaka treatment" | E="GW estimates this number as 33% of ALIMA's cost per child treated (excluding RUTF, etc.). In our case, I think this is probably quite high -> I don't think the Gombe state government is paying this amount for every child that we treat, but using this estimate for the sake of having an estimate and for mirroring GW. I just take the cost from the ALIMA CEA, instead of doing 33% of our costs, because…"
    B  entered values: B=13.61  fmt "$"#,##0.00
[131] A="Government cost - additional cost per child going from gov treatment to Taimaka treatment" | E="GW estimates this number with the ratio between treatment effect for gov vs. NGO, but using Roodman's direct statistics. To stay true to their methodology, I estimate it using the difference between corrected mortality reduction %s, accounting for the adjustments I make for GSG treatment program quality."
    B  =average(B57/B63,B56/B62)*B130   <- as written in B131  fmt "$"#,##0.00
        values: B=12.94848751
[132] A="Total government spending caused by Taimaka treatment program existing" [note] | E="GW calculation. Again, this strikes me as high for Gombe, but not sure I have a better estimate that I could support to GW, just my gut here."
    B  =B130*sum(B72:B73)+B131*sum(B74:B75)   <- as written in B132  fmt "$"#,##0.00
        values: B=322883.3808
[134] A="Total expenditure attributable to different actors:"
[135] A="Taimaka" | E="In reality, this is funding from a notional funder like GW, channeled through Taimaka."
    B  =B127   <- as written in B135  fmt "$"#,##0.00
        values: B=2196500
[136] A="Government" | E="Causally downstream of Taimaka's spending - i.e., is spent b/c Taimaka is spending money on treatment program."
    B  =B132   <- as written in B136  fmt "$"#,##0.00
        values: B=322883.3808
[137] A="Total expenditures" | E="No funding from UNICEF or other philanthropic funders, as in GW model, b/c we would be getting our RUTF using unrestricted funding, just part of our normal costs."
    B  =B135+B136   <- as written in B137  fmt "$"#,##0.00
        values: B=2519383.381
[139] A="Units of value generated per dollar spent, before accounting for leverage/funging" | E="Calculation from GW."
    B  =B124/B137   <- as written in B139  fmt #,##0.00
        values: B=0.06638553714
[141] A="Counterfactual value of actor spending (in units of value/$)"
[142] A="Government"
    B  entered values: B=0.005071038557  fmt 0.00000
[143] A="Other philanthropic funders"
    B  entered values: B=0.01790358998  fmt 0.00000
[145] A="If Taimaka did not run its treatment program, what is the probably of other scenarios obtaining?" | E="GW also adds a third scenario, "government would run the treatment program themselves," but put a 0% probability on it, so I don't bother to model it here."
[146] A="Scenario 1: Some other NGO/philanthropic funder would run/fund the treatment program"
    B  entered values: B=0.25  fmt 0%
[147] A="Scenario 2: Treatment program does not take place"
    B  entered values: B=0.75  fmt 0%
[149] A="Scenario 1 - some other org/funder does treatment program" | E="Assumes they do it just as well w/ same costs"
[150] A="Change in this org/funder's spending (that is spent on treatment program)" | E="Calculation from GW. Assumption is that they just take over Taimaka's costs."
    B  =B135   <- as written in B150  fmt #,##0.00
        values: B=2196500
[151] A="Upside (units of value) - this org/funder will spend money on this treatment program" | E="Calculation from GW."
    B  =B139*B150   <- as written in B151  fmt #,##0.00
        values: B=145815.8323
[152] A="Downside (units of value) - this org/funder will not spend money on whatever they otherwise would have spent money on" | E="Calculation from GW."
    B  =-B150*B143   <- as written in B152  fmt #,##0.00
        values: B=-39325.23538
[153] A="Net change in units of value from other spending in this scenario" | E="Calculation from GW (though structured differently to make clearer to understand). Positive, b/c this program is more valuable than the counterfactual this other org/funder would spend money on"
    B  =B151+B152   <- as written in B153  fmt #,##0.00
        values: B=106490.5969
[154] A="Net units of value in this scenario"
    B  =(B135/B137)*B124-B153   <- as written in B154  fmt #,##0.00
        values: B=39325.23538
[156] A="Scenario 2 - treatment program does not take place"
[157] A="Change in government's spending (that is not spent on treatment program)" | E="Calculation from GW. Because treatment program doesn't happen, government spends this money on something else."
    B  =B136   <- as written in B157  fmt "$"#,##0.00
        values: B=322883.3808
[158] A="Upside (units of value) - government will spend this money on some other program" | E="Calculation from GW."
    B  =B157*B142   <- as written in B158  fmt #,##0.00
        values: B=1637.354073
[159] A="Downside (units of value) - government will not spend money on this treatment program" | E="Calculation from GW."
    B  =-B157*B139   <- as written in B159  fmt #,##0.00
        values: B=-21434.78667
[160] A="Net change in units of value from other spending in this scenario" | E="Calculation from GW (though structured differently to make clearer to understand). Negative, b/c this program is more valuable than the counterfactual government would spend money on"
    B  =B158+B159   <- as written in B160  fmt #,##0.00
        values: B=-19797.4326
[161] A="Net units of value in this scenario"
    B  =(B135/B137)*B124-B160   <- as written in B161  fmt #,##0.00
        values: B=165613.2649
[163] A="Overall units of value, weighted by probability of each scenario" | E="Units of value, adjusted for leverage and funging."
    B  =B154*B146+B147*B161   <- as written in B163  fmt #,##0.00
        values: B=134041.2575
[165] A="Results"
[166] A="Units of value per dollar donated" | E="Calculation from GW."
    B  =B163/B127   <- as written in B166  fmt #,##0.00
        values: B=0.06102492945
[167] A="Total units of value per $10,000 donated" | E="Calculation from GW."
    B  =10000*B166   <- as written in B167  fmt 0.00
        values: B=610.2492945
[168] A="Units of value per $10,000 donated, GiveDirectly"
    B  entered values: B=33.5
[169] A="Cost-effectiveness in multiples of GiveDirectly" | E="Calculation from GW."
    B  =B167/B168   <- as written in B169  fmt 0.0
        values: B=18.21639685
```
