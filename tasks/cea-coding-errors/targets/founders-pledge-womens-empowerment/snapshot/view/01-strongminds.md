# StrongMinds

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="StrongMinds cost-effectiveness analysis" | B="Conservative estimate" | C="Best guess estimate" | D="Optimistic estimate" | E="Sources"
[2] A="Treatment of depression"
[3] A="Average reduction in PHQ-9 score per participant first reported"
    C  =4.5   <- as written in C3  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=4.5
    E  =HYPERLINK("https://drive.google.com/file/d/1qSQuM_BF8H-ufzfsETyq2c8jYZ-KHo4d/view?usp=sharing","StrongMinds Impact Evaluation 'Phase 2' (2015)")   <- as written in E3  (pattern 2 of 2 in this row)
        values: E=StrongMinds Impact Evaluation 'Phase 2' …
[4] A="Adjustment to average reduction in PHQ-9 score per participant" | E="Estimate"
    C  =(10/95)*13   <- as written in C4  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=1.368421053
    F  =HYPERLINK("https://drive.google.com/file/d/10U7ygPOZbONl6z3lc2bS2xlyP30ji4BM/view?usp=sharing","StrongMinds 'Follow Up Evaluations for Phase 1 & Phase 2' (2017)")   <- as written in F4  (pattern 2 of 2 in this row)
        values: F=StrongMinds 'Follow Up Evaluations for P…
[5] A="Adjusted average reduction in PHQ-9 score per participant" | E="Calculation"
    C  =C3-C4   <- as written in C5  fmt 0.00
        values: C=3.131578947
[6] A="Minimum PHQ-9 score"
    C  entered values: C=0
    E  =HYPERLINK("https://patient.info/doctor/patient-health-questionnaire-phq-9","Patient.info")   <- as written in E6
        values: E=Patient.info
[7] A="Maximum PHQ-9 score"
    C  entered values: C=27
    E  =HYPERLINK("https://patient.info/doctor/patient-health-questionnaire-phq-9","Patient.info")   <- as written in E7
        values: E=Patient.info
[8] A="DALY weighting of severe major depressive disorder"
    C  entered values: C=0.658
    E  =HYPERLINK("http://ghdx.healthdata.org/record/global-burden-disease-study-2016-gbd-2016-disability-weights","Global Burden of Disease Study 2016 (GBD 2016) Disability Weights")   <- as written in E8
        values: E=Global Burden of Disease Study 2016 (GBD…
[9] A="Adjusted DALY weighting per point on PHQ-9 scale" | E="Calculation"
    C  =C8/C7   <- as written in C9  fmt 0.00000
        values: C=0.02437037037
[10] A="DALYs averted per year per participant directly post-treatment" | E="Calculation"
    C  =C5*C9   <- as written in C10  fmt 0.00000
        values: C=0.07631773879
[11] A="Retention rate of benefits"
    B  =1/SQRT(2)   <- as written in B11  (pattern 1 of 5 in this row)  fmt 0.00%
        values: B=0.7071067812
    C  =MEDIAN(B11,D11)   <- as written in C11  (pattern 2 of 5 in this row)  fmt 0.00%
        values: C=0.7504036536
    D  =1/(2^(1/3))   <- as written in D11  (pattern 3 of 5 in this row)  fmt 0.00%
        values: D=0.793700526
    E  =HYPERLINK("https://link.springer.com/article/10.1007%2Fs00737-012-0280-4","Reay et al. (2012)")   <- as written in E11  (pattern 4 of 5 in this row)  fmt 0
        values: E=Reay et al. (2012)
    F  =HYPERLINK("https://drive.google.com/open?id=10U7ygPOZbONl6z3lc2bS2xlyP30ji4BM","StrongMinds 'Follow Up Evaluations for Phase 1 & Phase 2' (2017)")   <- as written in F11  (pattern 5 of 5 in this row)
        values: F=StrongMinds 'Follow Up Evaluations for P…
[12] A="Total DALYs averted per participant" | E="Calculation"
    B  =1/(1-B11)*C10*(1+B11)/2   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.2224061894
    C  =1/(1-C11)*C10*(1+C11)/2   <- as written in C12  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.2676057778
    D  =1/(1-D11)*C10*(1+D11)/2   <- as written in D12  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.3317777926
[13] A="Cost per beneficiary (USD)"
    C  entered values: C=101
    E  =HYPERLINK("https://drive.google.com/open?id=1cw2iOys9_Lcofl9wJVCJ4_sfaMoYn8vp","StrongMinds Q2 2018 Report")   <- as written in E13
        values: E=StrongMinds Q2 2018 Report
[14] A="Cost per DALY averted (USD)" | E="Calculation"
    B  =C13/B12   <- as written in B14  (pattern 1 of 3 in this row)  fmt 0
        values: B=454.1240523
    C  =C13/C12   <- as written in C14  (pattern 2 of 3 in this row)  fmt 0
        values: C=377.4208496
    D  =C13/D12   <- as written in D14  (pattern 3 of 3 in this row)  fmt 0
        values: D=304.420616
[15] A="Cost per equivalent of a year of severe major depressive disorder prevented (USD)" | E="Calculation"
    B  =B14*C8   <- as written in B15  (pattern 1 of 3 in this row)  fmt 0
        values: B=298.8136264
    C  =C14*C8   <- as written in C15  (pattern 2 of 3 in this row)  fmt 0
        values: C=248.342919
    D  =D14*C8   <- as written in D15  (pattern 3 of 3 in this row)  fmt 0
        values: D=200.3087653
```
