# Mortality Ceiling Analysis (Scr

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Model GW spreadsheet can be found here." | B="I have not stopped to really think about any of these calculations, just implementing what GW did. I have no opinion currently on whether GW did this correctly or not. (My guess is not b/c I'm skeptical of the way they use prevalence data a lot of the time)." | N="Key"
[2] N="Came from GW CEA"
[3] A="Ceiling Analysis" | D="Notes" | N="Came from Taimaka program data"
[4] A="Annual target cohort, children 6-59 months old" | D="GW calculation, but with input data adjusted for Gombe." | N="Came from Taimaka research"
    B  =B40   <- as written in B4  fmt #,##0.00
        values: B=148693.0616
[5] A="Annual all-cause mortality rate in children 6-59 months" | D="From malnutrition model (see mortality + treatment scratch), not adjusted for age breakdown. See their ceiling analysis for details as to why. This is same # as GW analysis, b/c we pull this number from them." | N="Calculation" | O=""GW calculation" means the formula being used is the same as GW, not that the inputs are the same."
    B  entered values: B=0.0371  fmt 0.00%
[6] A="Annual number of deaths in cohort" | D="GW calculation" | N="Used on another sheet"
    B  =B5*B4   <- as written in B6  fmt 0.00
        values: B=5516.512584
[7] A="Maximum plausible percentage of deaths in cohort that occur in untreated malnourished children during the year" | D="GW subjective estimate"
    B  entered values: B=0.9  fmt 0%
[8] A="Maximum plausible percentage of deaths in cohort without intervention, among children who are untreated malnourished at the time of the survey" | D="GW calculation, with a different ICF estimate b/c our prevalance data is different."
    B  =B7/E47   <- as written in B8  fmt 0.00%
        values: B=0.1707321394
[9] A="Maximum plausible number of deaths in cohort who are untreated malnourished children at the time of the survey" | D="GW calculation"
    B  =B6*B8   <- as written in B9  fmt 0.00
        values: B=941.8459954
[11] A="Prevalence of untreated SAM, children 6-59 months" | D="Taimaka program data inputted into a GW calculation. See mortality+treatment scratch"
    B  entered values: B=0.01505045229  fmt 0.00%
[12] A="Prevalence of untreated MAM, children 6-59 months" | D="Taimaka program data inputted into a GW calculation. See mortality+treatment scratch"
    B  entered values: B=0.04547942447  fmt 0.00%
[13] A="Number of children with untreated malnutrition (MAM and SAM), at the time of the survey" | D="GW calculation"
    B  =B4*(B11+B12)   <- as written in B13  fmt 0.00
        values: B=9000.372691
[14] A="Percentage of children 6-59 months with untreated malnutrition (MAM and SAM), at the time of the survey" | D="GW calculation. Much lower than in GW ceiling analysis b/c prevalence is lower."
    B  =B13/B4   <- as written in B14  fmt 0.00%
        values: B=0.06052987676
[15] A="Maximum annual all-cause mortality rate in children 6-59 months with untreated GAM" | D="GW calculation. Higher than in GW ceiling analysis b/c prevalence is lower (not sure that makes intuitive sense to me (also not sure if it needs to))."
    B  =B9/B13   <- as written in B15  fmt 0.00%
        values: B=0.1046452217
[17] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished/treated malnourished children" | D="From Roodman."
    B  entered values: B=6.39  fmt 0.00
[18] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished/treated malnourished children" | D="From Roodman."
    B  entered values: B=2.44
[20] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM (from main malnutrition model)" | D="See mortality + treatment scratch."
    B  entered values: B=0.2676406653  fmt 0.00%
[21] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM (from main malnutrition model)" | D="See mortality + treatment scratch."
    B  entered values: B=0.1021976875  fmt 0.00%
[22] A="Annual all-cause mortality rate of children 6-59 months with untreated GAM" | D="GW calculation."
    B  =average.weighted(B20:B21,B11:B12)   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  fmt 0.00%
        values: B=0.1433342597
[24] A="Maximum annual all-cause mortality rate of children 6-59 months with untreated SAM" | D="GW calculation. I have not thought through the logic of these calculations at all, just copied them by rote."
    B  =B25*(B17/B18)   <- as written in B24  fmt 0.00%
        values: B=0.1953986214
[25] A="Maximum annual all-cause mortality rate of children 6-59 months with untreated MAM" | D="GW calculation. I have not thought through the logic of these calculations at all, just copied them by rote."
    B  =B15/(B12/(B11+B12)+((B11/(B11+B12))*(B17/B18)))   <- as written in B25  fmt 0.00%
        values: B=0.07461230615
[26] A="Mortality rates for non-malnourished children" | D="GW calculation. I have not thought through the logic of these calculations at all, just copied them by rote."
    B  =(B5-B15*B14)/(1-B14)   <- as written in B26  fmt 0.00%
        values: B=0.03274807455
[28] A="% change in untreated SAM mortality rate in children 6-59 months compared to main model" | D="GW calculation. I have not thought through the logic of these calculations at all, just copied them by rote."
    B  =(B24-B20)/B20   <- as written in B28  fmt 0%
        values: B=-0.2699217767
[29] A="% change in untreated MAM mortality rate in children 6-59 months compared to main model" | D="GW calculation. I have not thought through the logic of these calculations at all, just copied them by rote."
    B  =(B25-B21)/B21   <- as written in B29  fmt 0%
        values: B=-0.2699217767
[31] A="Adjustment for CEA" | D="Used on main sheet. Essentially a GW calculation (from ceiling analysis spreadsheet), but adding in our results to the average they use. They average together results across geographic areas and protocols b/c they are skeptical of their input data. Following that logic (b/c I am also skeptical of my input data), I average in our results with theirs on the thought that more data is perhaps helpful.…"
    B  =1+average(B28:B29,B63:C66)   <- as written in B31  fmt 0%
        values: B=0.4770156447
[33] A="Supplementary calculations"
[34] A="Population Estimates"
[35] A="Funakaye LGA, 2020 estimate" | D="Sourced from UNFPA, projections from 2006 census."
    B  entered values: B=400032  fmt #,##0.00
[36] A="Yamaltu/Deba 2020 estimate" | D="Sourced from UNFPA, projections from 2006 census."
    B  entered values: B=257083  fmt #,##0.00
[37] A="Total population in LGAs serviced by us"
    B  =B35+B36   <- as written in B37  fmt #,##0.00
        values: B=657115
[38] A="Total population 6-59 months" | D="ALIMA + GW use 20% as calculation in source spreadsheet. Seems high to me (e.g., 2018 DHS estimates 18% U5 in rural households) but matching for simplicity."
    B  =0.2*B37   <- as written in B38  fmt #,##0.00
        values: B=131423
[39] A="Adjustment for population growth" | D="GW in their spreadsheet takes source data from 2022 and adjusts it for three years of growth at a 2.5% growth rate (see Caseload sheet of their model, lines 33 and 34, and line 38 of their ceiling analysis)"
[40] A="Adjusted total population 6-59 months" | D="In our case, we need to do 5 years of growth, from 2020 data"
    B  =B38*(1+2.5%)^5   <- as written in B40  fmt #,##0.00
        values: B=148693.0616
[42] A="ICF Estimates"
[43] A="Nigeria SAM ICF, best guess" | D="From GW, which they estimated based on an internal analysis of ALIMA data and published research. See their ceiling analysis for details."
    B  entered values: B=7.2  fmt 0.0
[44] A="Nigeria MAM ICF, best guess" | D="From GW, which they estimated based on an internal analysis of ALIMA data and published research. See their ceiling analysis for details."
    B  entered values: B=3.6  fmt 0.0
[45] A="GAM ICF, weighted by SAM and MAM mortality ratios and prevalence rates"
[46] B="Mortality Ratio" | C="Prevalence" | D="Overall weight" | E="Nigeria GAM ICF, best guess"
[47] A="SAM"
    B  entered values: B=6.39
    C  =B11   <- as written in C47  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.01505045229
    D  =B47*C47   <- as written in D47  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.0961723901
    E  =average.weighted(B43,D47,B44,D48)   <- Google-only formula recovered from the export wrapper, as in E47; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: E=5.271415231
[48] A="MAM"
    B  entered values: B=2.44
    C  =B12   <- as written in C48  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=0.04547942447
    D  =B48*C48   <- as written in D48  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.1109697957
[50] A="Effect-size sense check" | D="This is currently unused and left unfinished - was trying to sense check 90% adjustment GW applies to Nigeria program, but requires further progress on main CEA to check (and is notably calculated in a weird recursive way)"
[51] A="Annual all-cause mortality rate in children 6-59 months"
    B  =B5   <- as written in B51  fmt 0.00%
        values: B=0.0371
[52] A="SAM coverage with ALIMA, average over 5-year period" | D="GW uses a calculation to estimate changes in coverage over time with ALIMA program. We're not operating at sufficient scale to meaningfully affect that I don't think, so just use current coverage. Probably flawed + should be revisited."
    B  entered values: B=0.5138344988  fmt 0.00%
[53] A="MAM coverage with ALIMA, average over 5-year period" | D="GW uses a calculation to estimate changes in coverage over time with ALIMA program. We're not operating at sufficient scale to meaningfully affect that I don't think, so just use current coverage. Probably flawed + should be revisited."
    B  entered values: B=0.445922777  fmt 0.00%
[54] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished/treated malnourished children" | D="From Roodman."
    B  =B17   <- as written in B54  fmt 0.00
        values: B=6.39
[55] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished/treated malnourished children" | D="From Roodman."
    B  =B18   <- as written in B55
        values: B=2.44
[56] A="Annual number of MAM deaths averted"
[57] A="Annual number of SAM deaths averted"
[58] A="Out of catchment (OOC) caseload adjustment"
    B  entered values: B=0.8  fmt 0%
[59] A="Program averts what % of total mortality in the covered area in the 6-59 month age bracket?"
[61] A="Other calculated % changes used for averaging to get final adjustment" | D="These are just from the original ceiling analysis"
[62] B="SAM" | C="MAM"
[63] A="Combined protocol, Niger"
    B:C  entered values: B=-0.55, C=-0.55  fmt 0%
[64] A="Combined protocol, Nigeria (Kaita)"
    B:C  entered values: B=-0.56, C=-0.56  fmt 0%
[65] A="Standard protocol, Niger"
    B:C  entered values: B=-0.82, C=-0.53  fmt 0%
[66] A="Standard protocol, Nigeria (Kaita)"
    B:C  entered values: B=-0.56, C=-0.56  fmt 0%
```
