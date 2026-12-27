# MR ceiling analysis (standard p

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Standard Protocol"
[3] B="ALIMA Niger, Dakoro and Mirriah" | C="ALIMA Nigeria, Kaita" | D="Notes"
[4] A="Annual target cohort, children 6-59 months old" | D="From ALIMA data"
    B:C  =B36   <- as written in B4  fmt #,##0
        values: B=284513.6, C=77708.0304
[5] A="Annual all-cause mortality rate in children 6-59 months, 2019" | D="From main malnutrition CEA model. Note that we use the mortality rate for all children 6-59 months rather than mortality rates adjusted for the age distribution of CMAM admissions. This is to match prevalence rates, which are for children 6-59 months old, since (1) the adjustment we are calculating is highly sensitive to prevalence; (2) we do not know prevalence rates in children 6-59 months with …" [note]
    B:C  entered values: B=0.03631015933, C=0.0371019185  fmt 0.00%
[6] A="Annual number of deaths in cohort" | D="Calc"
    B:C  =B4*B5   <- as written in B6  fmt #,##0
        values: B=10330.73415, C=2883.117011
[7] A="Maximum plausible percentage of deaths in cohort that occur in untreated malnourished children during the year" | D="Subjective guess. Set to be a plausibility cap rather than a best guess."
    B:C  entered values: B=0.9, C=0.9  fmt 0%
[8] A="Maximum plausible percentage of deaths in cohort without intervention, among children who are untreated malnourished at the time of the survey" [note] | D="Calc. In order to translate annual mortality figures to point-in-time figures, we divide row 7 by the GAM incidence correction factor, adjusted to account for the fact that SAM cases have a higher mortality rate than MAM cases. See "Incidence correction factor (ICF) estimates" tab for details."
    B  =B7/'Incidence correction factor (IC'!$E$23   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1700092035
    C  =C7/'Incidence correction factor (IC'!E9   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1972151103
[9] A="Maximum plausible number of deaths in cohort who are untreated malnourished children at the time of the survey" | D="Calc"
    B:C  =B6*B8   <- as written in B9  fmt #,##0
        values: B=1756.319884, C=568.5942392
[11] A="Prevalence of untreated MAM in children 6-59 months" | D="These estimates come from our internal, unpublished analsysis of ALIMA's data from November 2022"
    B:C  entered values: B=0.1202624, C=0.1404444378  fmt 0.00%
[12] A="Prevalence of untreated SAM in children 6-59 months" | D="These estimates come from our internal, unpublished analsysis of ALIMA's data from November 2022"
    B:C  entered values: B=0.03799489434, C=0.0196  fmt 0.00%
[13] A="Number of children with untreated malnutrition (MAM and SAM), at the time of the survey" [note] | D="Calc"
    B:C  =B4*(B11+B12)   <- as written in B13  fmt #,##0
        values: B=45026.35254, C=12436.73803
[14] A="Percentage of children 6-59 months with untreated malnutrition (MAM and SAM), at the time of the survey" | D="Calc"
    B:C  =B13/B4   <- as written in B14  fmt 0.00%
        values: B=0.1582572943, C=0.1600444378
[15] A="Maximum annual all-cause mortality rate in children 6-59 months with untreated GAM" | D="Calc"
    B:C  =B9/B13   <- as written in B15  fmt 0.00%
        values: B=0.03900648809, C=0.04571892064
[17] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished/treated malnourished children" | D="From analyses of historical cohorts conducted by David Roodman for Nigeria. Subjective guess for Niger." [note]
    B:C  entered values: B=6.6, C=2.44
[18] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished/treated malnourished children" | D="From analyses of historical cohorts conducted by David Roodman" [note]
    B:C  entered values: B=6.9, C=6.39  fmt 0.00
[20] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM (from main malnutrition model)" | D="These estimates come from our internal, unpublished analsysis of ALIMA's data from November 2022"
    B:C  entered values: B=0.082233071, C=0.086981689  fmt 0.00%
[21] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM (from main malnutrition model)" | D="These estimates come from our internal, unpublished analsysis of ALIMA's data from November 2022"
    B:C  entered values: B=0.2233890515, C=0.2277922102  fmt 0.00%
[22] A="Annual all-cause mortality rate of children 6-59 months with untreated GAM (from main malnutrition model)" | D="Calc"
    B:C  =AVERAGE.WEIGHTED(B20:B21,B11:B12)   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1161222297, C=0.1042261884
[24] A="Maximum annual all-cause mortality rate of children 6-59 months with untreated MAM" | D="Calc"
    B:C  =B15/(B11/(B11+B12)+((B12/(B11+B12))*(B18/B17)))   <- as written in B24  fmt 0.0%
        values: B=0.03858541067, C=0.03815460391
[25] A="Maximum annual all-cause mortality rate of children 6-59 months with untreated SAM" | D="Calc"
    B:C  =B24*(B18/B17)   <- as written in B25  fmt 0.0%
        values: B=0.04033929297, C=0.09992127828
[26] A="Mortality rates for non-malnourished children" | D="Calc"
    B:C  =(B5-B15*B14)/(1-B14)   <- as written in B26  fmt 0.0%
        values: B=0.03580321857, C=0.03546004204
[28] A="% change in untreated SAM mortality rate in children 6-59 months compared to main model" | D="Calc"
    B:C  =(B25-B21)/B21   <- as written in B28  fmt 0%
        values: B=-0.8194213517, C=-0.561349011
[29] A="% change in untreated MAM mortality rate in children 6-59 months compared to main model" | D="Calc"
    B:C  =(B24-B20)/B20   <- as written in B29  fmt 0%
        values: B=-0.5307798894, C=-0.5613490109
[31] A="Supplementary calculations"
[32] A="Population estimates"
[33] A="Baseline target population, 6-59 months old, district 1" | D="ALIMA data"
    B:C  entered values: B=132686, C=72072  fmt #,##0
[34] A="Baseline target population, 6-59 months old, district 2" | C="N/A" | D="ALIMA data"
    B  entered values: B=121344  fmt #,##0
[35] A="Adjustment for growth rate" [note] | D="From main malnutrition CEA model"
    B  =112%   <- as written in B35  fmt 0.00%
        values: B=1.12
    C  entered values: C=1.0782  fmt 0.00%
[36] A="Average annual target population, 6-59 months old, adjusted for population growth" | D="Calc"
    B:C  =sum(B33:B34)*B35   <- as written in B36  fmt #,##0
        values: B=284513.6, C=77708.0304
[38] A="% of children who become malnourished during a year"
[39] A="Estimate of untreated SAM yearly cases among 6-59 months old in target areas" | D="Calc"
    B  =B4*B12*('Incidence correction factor (IC'!$D$14+1)   <- as written in B39  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=97290.57753
    C  =C4*C12*('Incidence correction factor (IC'!$D$4+1)   <- as written in C39  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=12489.23465
[40] A="Estimate of untreated MAM yearly cases among 6-59 months old in target areas" | D="Calc"
    B  =B4*B11*('Incidence correction factor (IC'!$D$15+1)   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=184767.9572
    C  =C4*C11*('Incidence correction factor (IC'!$D$5+1)   <- as written in C40  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=50202.83894
[41] A="Number of children treated as a percent of number of cases treated" [note] | D="From main malnutrition CEA model"
    B  entered values: B=0.95  fmt 0.00%
    C  =95%   <- as written in C41  fmt 0.00%
        values: C=0.95
[42] A="Untreated malnourished children a year" | D="Calc"
    B:C  =(B39+B40)*B41   <- as written in B42  fmt #,##0
        values: B=267955.608, C=59557.46991
[44] A="Children who suffer MAM during the year as a % of population" | D="Calc"
    B:C  =B46*(B40/sum(B39:B40))   <- as written in B44  fmt 0.00%
        values: B=0.616946112, C=0.613742193
[45] A="Children who suffer SAM during the year as a % of population" | D="Calc"
    B:C  =B46-B44   <- as written in B45  fmt 0.00%
        values: B=0.3248563466, C=0.152684
[46] A="Children who become malnourished untreated during the year as a % of population" | D="Calc"
    B:C  =B42/B4   <- as written in B46  fmt 0.00%
        values: B=0.9418024586, C=0.766426193
[48] A="Check - population mortality" | D="Calc"
    B:C  =B15*B14+B26*(1-B14)   <- as written in B48  fmt 0.0%
        values: B=0.03631015933, C=0.0371019185
```
