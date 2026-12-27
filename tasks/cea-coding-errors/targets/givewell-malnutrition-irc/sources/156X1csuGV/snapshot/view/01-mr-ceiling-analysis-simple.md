# MR ceiling analysis_simple

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="DRC (Tanganyika)" | C="Burkina Faso (Kadiogo)" | D="Somalia (Banadir, Galgadud, Mudug, Nugal)" | E="Niger (Tillabéri)" | F="Chad (Guera)" | G="Sources/Notes"
[3] A="Annual all-cause mortality rate in children 6-59 months" | G="From main malnutrition CEA model here Note that we use the mortality rate for all children 6-59 months rather than mortality rates adjusted for the age distribution of CMAM admissions. This is to match prevalence rates, which are for children 6-59 months old, since (1) the adjustment we are calculating is highly sensitive to prevalence; (2) we do not know prevalence rates in children 6-59 months w…" [note]
    B:F  entered values: B=0.0122539917, C=0.0095261675, D=0.01387330319, E=0.0223291736, F=0.0183107978  fmt 0.00%
[4] A="Maximum plausible percentage of deaths in cohort that occur in untreated malnourished children during the year" | G="Subjective guess. Set to be a plausibility cap rather than a best guess."
    B:F  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9  fmt 0%
[5] A="GAM ICF (standard protocol), weighted by SAM and MAM mortality ratios and prevalence rates" | G="Calc"
    B  ='Incidence correction factor (IC'!F33   <- as written in B5  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=5.355696858
    C  ='Incidence correction factor (IC'!F53   <- as written in C5  (pattern 2 of 5 in this row)  fmt 0.00
        values: C=7.080276212
    D  ='Incidence correction factor (IC'!F76   <- as written in D5  (pattern 3 of 5 in this row)  fmt 0.00
        values: D=6.515902046
    E  ='Incidence correction factor (IC'!F85   <- as written in E5  (pattern 4 of 5 in this row)  fmt 0.00
        values: E=11.49227645
    F  ='Incidence correction factor (IC'!F12   <- as written in F5  (pattern 5 of 5 in this row)  fmt 0.00
        values: F=8.85631217
[6] A="Maximum plausible percentage of deaths in cohort without intervention, among children who are untreated malnourished at the time of the survey" [note] | G="Calc. In order to translate annual mortality figures to point-in-time figures, we divide row 4 by the GAM incidence correction factor, adjusted to account for differences in prevalence of SAM and MAM and the mortality caused by each. See "Incidence correction factor (ICF) estimates" tab for details."
    B:F  =B4/B5   <- as written in B6  fmt 0%
        values: B=0.1680453588, C=0.127113685, D=0.1381236234, E=0.07831346591, F=0.1016224341
[7] A="Prevalence of untreated MAM in children 6-59 months" | G="From main malnutrition CEA model here" [note]
    B:F  entered values: B=0.04893564724, C=0.02462953982, D=0.0842220857, E=0.02350042436, F=0.05277011691  fmt 0.0%
[8] A="Prevalence of untreated SAM in children 6-59 months" | G="From main malnutrition CEA model here" [note]
    B:F  entered values: B=0.01428590406, C=0.001338159767, D=0.009, E=0.006368780619, F=0.01017179359  fmt 0.0%
[9] A="Maximum annual all-cause mortality rate in children 6-59 months with untreated GAM" | G="Calc"
    B:F  =B3*B6/sum(B7:B8)   <- as written in B9  fmt 0.0%
        values: B=0.03257158974, C=0.04663124858, D=0.02055554636, E=0.05854440977, F=0.02956357423
[10] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM (from main malnutrition model)" | G="From main malnutrition CEA model here" [note]
    B:F  entered values: B=0.031912485, C=0.02881757, D=0.03203833, E=0.0642743079, F=0.051862131  fmt 0.00%
[11] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM (from main malnutrition model)" | G="From main malnutrition CEA model here" [note]
    B:F  entered values: B=0.0929252444, C=0.081745458, D=0.092832376, E=0.1746034349, F=0.140912224  fmt 0.00%
[12] A="Annual all-cause mortality rate of children 6-59 months with untreated GAM (from main malnutrition model)" | G="Calc"
    B:F  =AVERAGE.WEIGHTED(B10:B11,B7:B8)   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  fmt 0.00%
        values: B=0.04569927778, C=0.03154503417, D=0.03790760883, E=0.08779893824, F=0.06625316486
[13] A="% change in untreated GAM mortality rate in children 6-59 months compared to main model" | G="Calc"
    B:F  =(B9-B12)/B12   <- as written in B13  fmt 0%
        values: B=-0.2872624838, C=0.4782437174, D=-0.4577461624, E=-0.3331991145, F=-0.5537786867
[15] A="Adjustment for CEA" [note]
    B:F  =if(B13>0,100%, 1+B13)   <- as written in B15  fmt 0.0%
        values: B=0.7127375162, C=1, D=0.5422538376, E=0.6668008855, F=0.4462213133
```
