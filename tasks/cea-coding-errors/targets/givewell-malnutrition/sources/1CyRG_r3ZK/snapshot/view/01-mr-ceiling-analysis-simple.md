# MR ceiling analysis_simple

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Sources"
    B:C  ='MR ceiling analysis (combined p'!B3   <- as written in B1
        values: B=ALIMA Niger, Dakoro and Mirriah, C=ALIMA Nigeria, Kaita
[3] D=""From main malnutrition CEA model. Note that we use the mortality rate for all children 6-59 months rather than mortality rates adjusted for the age distribution of CMAM admissions. This is to match prevalence rates, which are for children 6-59 months old, since (1) the adjustment we are calculating is highly sensitive to prevalence; (2) we do not know prevalence rates in children 6-59 months with…"
    A:C  ='MR ceiling analysis (combined p'!A5   <- as written in A3
        values: A=Annual all-cause mortality rate in child…, B=0.0363, C=0.0371
[4] D="Subjective guess. Set to be a plausibility cap rather than a best guess."
    A:C  ='MR ceiling analysis (combined p'!A7   <- as written in A4
        values: A=Maximum plausible percentage of deaths i…, B=0.9, C=0.9
[5] A="GAM ICF (combined protocol), weighted by SAM and MAM mortality ratios and prevalence rates" | D="Calc"
    B  ='Incidence correction factor (IC'!E19   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=6.091898938
    C  ='Incidence correction factor (IC'!E9   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=4.563544846
[6] D="Calc"
    A  ='MR ceiling analysis (combined p'!A8   <- as written in A6  (pattern 1 of 2 in this row)
        values: A=Maximum plausible percentage of deaths i…
    B:C  =B4/B5   <- as written in B6  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.1477371849, C=0.1972151103
[7] D="From main malnutrition CEA model" [note]
    A:C  ='MR ceiling analysis (combined p'!A11   <- as written in A7  fmt 0
        values: A=Prevalence of untreated MAM in children …, B=0.06794, C=0.140448
[8] D="From main malnutrition CEA model" [note]
    A:C  ='MR ceiling analysis (combined p'!A12   <- as written in A8  fmt 0
        values: A=Prevalence of untreated SAM in children …, B=0.022176, C=0.0196
[9] D="Calc"
    A  ='MR ceiling analysis (combined p'!A15   <- as written in A9  (pattern 1 of 2 in this row)  fmt 0
        values: A=Maximum annual all-cause mortality rate …
    B:C  =B3*B6/sum(B7:B8)   <- as written in B9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.05951062867, C=0.04571553904
[11] D="Calc"
    A:C  ='MR ceiling analysis (combined p'!A22   <- as written in A11  fmt 0
        values: A=Annual all-cause mortality rate of child…, B=0.1334340644, C=0.1042253977
[12] A="% change in untreated GAM mortality rate in children 6-59 months compared to main model" | D="Calc"
    B:C  =(B9-B11)/B11   <- as written in B12  fmt 0%
        values: B=-0.5540072249, C=-0.5613781283
```
