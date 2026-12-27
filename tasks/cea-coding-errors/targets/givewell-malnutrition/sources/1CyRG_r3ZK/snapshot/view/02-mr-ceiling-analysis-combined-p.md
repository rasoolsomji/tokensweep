# MR ceiling analysis (combined p

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Combined Protocol"
[3] B="ALIMA Niger, Dakoro and Mirriah" | C="ALIMA Nigeria, Kaita" | D="Notes"
[4] A="Annual target cohort, children 6-59 months old" | D="From ALIMA data"
    B:C  =B38   <- as written in B4  fmt #,##0
        values: B=284513.6, C=77708.0304
[5] A="Annual all-cause mortality rate in children 6-59 months" | D="From main malnutrition CEA model. Note that we use the mortality rate for all children 6-59 months rather than mortality rates adjusted for the age distribution of CMAM admissions. This is to match prevalence rates, which are for children 6-59 months old, since (1) the adjustment we are calculating is highly sensitive to prevalence; (2) we do not know prevalence rates in children 6-59 months with …" [note]
    B:C  entered values: B=0.0363, C=0.0371  fmt 0.00%
[6] A="Annual number of deaths in cohort" | D="Calc"
    B:C  =B4*B5   <- as written in B6  fmt #,##0
        values: B=10327.84368, C=2882.967928
[7] A="Maximum plausible percentage of deaths in cohort that occur in untreated malnourished children during the year" | D="Subjective guess. Set to be a plausibility cap rather than a best guess."
    B:C  entered values: B=0.9, C=0.9  fmt 0%
[8] A="Maximum plausible percentage of deaths in cohort without intervention, among children who are untreated malnourished at the time of the survey" [note] | D="Calc. In order to translate annual mortality figures to point-in-time figures, we divide row 7 by the GAM incidence correction factor, adjusted to account for the fact that SAM cases have a higher mortality rate than MAM cases. See "Incidence correction factor (ICF) estimates" tab for details."
    B  =B7/'Incidence correction factor (IC'!$E$19   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1477371849
    C  =C7/'Incidence correction factor (IC'!E9   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1972151103
[9] A="Maximum plausible number of deaths in cohort who are untreated malnourished children at the time of the survey" | D="Calc"
    B:C  =B6*B8   <- as written in B9  fmt #,##0
        values: B=1525.806552, C=568.5648378
[11] A="Prevalence of untreated MAM in children 6-59 months" | D="From main malnutrition CEA model" [note]
    B:C  entered values: B=0.06794, C=0.140448  fmt 0.00%
[12] A="Prevalence of untreated SAM in children 6-59 months" | D="From main malnutrition CEA model" [note]
    B:C  entered values: B=0.022176, C=0.0196  fmt 0.00%
[13] A="Number of children with untreated malnutrition (MAM and SAM), at the time of the survey" [note] | D="Calc"
    B:C  =B4*(B11+B12)   <- as written in B13  fmt #,##0
        values: B=25639.22758, C=12437.01485
[14] A="Percentage of children 6-59 months with untreated malnutrition (MAM and SAM), at the time of the survey" | D="Calc"
    B:C  =B13/B4   <- as written in B14  fmt 0.00%
        values: B=0.090116, C=0.160048
[15] A="Maximum annual all-cause mortality rate in children 6-59 months with untreated GAM" | D="Calc"
    B:C  =B9/B13   <- as written in B15  fmt 0.00%
        values: B=0.05951062867, C=0.04571553904
[17] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished/treated malnourished children" | D="From analyses of historical cohorts conducted by David Roodman" [note]
    B:C  entered values: B=2.54, C=2.44
[18] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished/treated malnourished children" | D="From analyses of historical cohorts conducted by David Roodman" [note]
    B:C  entered values: B=6.9, C=6.39  fmt 0.00
[20] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM (from main malnutrition model)" | D="From main malnutrition CEA model" [note]
    B:C  entered values: B=0.09380845, C=0.08698135  fmt 0.00%
[21] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM (from main malnutrition model)" | D="From main malnutrition CEA model" [note]
    B:C  entered values: B=0.254833967, C=0.227791317  fmt 0.00%
[22] A="Annual all-cause mortality rate of children 6-59 months with untreated GAM (from main malnutrition model)" | D="Calc"
    B:C  =AVERAGE.WEIGHTED(B20:B21,B11:B12)   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1334340644, C=0.1042253977
[24] A="Maximum annual all-cause mortality rate of children 6-59 months with untreated MAM" | D="Calc"
    B:C  =B15/(B11/(B11+B12)+((B12/(B11+B12))*(B18/B17)))   <- as written in B24  fmt 0.0%
        values: B=0.04183789007, C=0.0381519223
[25] A="Maximum annual all-cause mortality rate of children 6-59 months with untreated SAM" | D="Calc"
    B:C  =B24*(B18/B17)   <- as written in B25  fmt 0.0%
        values: B=0.1136541108, C=0.09991425553
[26] A="Mortality rates for non-malnourished children" | D="Calc"
    B:C  =(B5-B15*B14)/(1-B14)   <- as written in B26  fmt 0.0%
        values: B=0.03400119157, C=0.03545835882
[28] A="% change in untreated SAM mortality rate in children 6-59 months compared to main model" | D="Calc"
    B:C  =(B25-B21)/B21   <- as written in B28  fmt 0%
        values: B=-0.5540072143, C=-0.5613781208
[29] A="% change in untreated MAM mortality rate in children 6-59 months compared to main model" | D="Calc"
    B:C  =(B24-B20)/B20   <- as written in B29  fmt 0%
        values: B=-0.5540072342, C=-0.5613781311
[31] A="Adjustment for CEA" | D="We calculate the adjustment by taking the average of difference among contexts for both Standard and Combined protocols. This is because (1) those areas are all close (north Nigeria/South Niger) and we would guess relatively similar (similar prevalence/ICF); we don’t think the data we have is good enough to justify applying significantly different adjustments among areas; (2) the ceiling mortality…"
    B  =1+average(B28:C29,'MR ceiling analysis (standard p'!B28:C29)   <- as written in B31  fmt 0%
        values: B=0.4120412546
[33] A="Supplementary calculations"
[34] A="Population estimates"
[35] A="Baseline target population, 6-59 months old, district 1" | D="ALIMA data"
    B:C  entered values: B=132686, C=72072  fmt #,##0
[36] A="Baseline target population, 6-59 months old, district 2" | C="N/A" | D="ALIMA data"
    B  entered values: B=121344  fmt #,##0
[37] A="Adjustment for growth rate" [note] | D="From main malnutrition CEA model"
    B  =112%   <- as written in B37  fmt 0.00%
        values: B=1.12
    C  entered values: C=1.0782  fmt 0.00%
[38] A="Average annual target population, 6-59 months old, adjusted for population growth" | D="Calc"
    B:C  =sum(B35:B36)*B37   <- as written in B38  fmt #,##0
        values: B=284513.6, C=77708.0304
[40] A="% of children who become malnourished during a year"
[41] A="Estimate of untreated SAM yearly cases among 6-59 months old in target areas" | D="Calc"
    B  =B4*B12*('Incidence correction factor (IC'!$D$14+1)   <- as written in B41  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=56784.36234
    C  =C4*C12*('Incidence correction factor (IC'!$D$4+1)   <- as written in C41  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=12489.23465
[42] A="Estimate of untreated MAM yearly cases among 6-59 months old in target areas" | D="Calc"
    B  =B4*B11*('Incidence correction factor (IC'!$D$15+1)   <- as written in B42  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=104381.2115
    C  =C4*C11*('Incidence correction factor (IC'!$D$5+1)   <- as written in C42  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=50204.11229
[43] A="Number of children treated as a percent of number of cases treated" [note] | D="From main malnutrition CEA model"
    B:C  entered values: B=0.95, C=0.95  fmt 0.00%
[44] A="Untreated malnourished children a year" | D="Calc"
    B:C  =(B41+B42)*B43   <- as written in B44  fmt #,##0
        values: B=153107.2952, C=59558.67959
[46] A="Children who suffer MAM during the year as a % of population" | D="Calc"
    B:C  =B48*(B42/sum(B41:B42))   <- as written in B46  fmt 0.00%
        values: B=0.3485322, C=0.61375776
[47] A="Children who suffer SAM during the year as a % of population" | D="Calc"
    B:C  =B48-B46   <- as written in B47  fmt 0.00%
        values: B=0.1896048, C=0.152684
[48] A="Children who become malnourished untreated during the year as a % of population" | D="Calc"
    B:C  =B44/B4   <- as written in B48  fmt 0.00%
        values: B=0.538137, C=0.76644176
[50] A="Check - population mortality" | D="Calc"
    B:C  =B15*B14+B26*(1-B14)   <- as written in B50  fmt 0.0%
        values: B=0.0363, C=0.0371
```
