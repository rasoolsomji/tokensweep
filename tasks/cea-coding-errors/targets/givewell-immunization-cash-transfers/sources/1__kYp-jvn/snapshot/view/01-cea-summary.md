# CEA Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This version is outdated. The most up-to-date version is here."
[2] B="High incentive" | D="Low incentive"
[3] B="Govt. pays for ZM (we fund mCCTs only) - Sindh province" | C="Govt. doesn't pay for ZM (i.e., we fund ZM and mCCTs) - Sindh province" | D="Govt. pays for ZM (we fund mCCTs only) - Sindh province" | E="Govt. doesn't pay for ZM (i.e., we fund ZM and mCCTs) - Sindh province" | F="Report section" | G="New Incentives (for reference)" | H="Comparison (vs. High incentive)"
[4] A="Cohort" | F="N/A"
    B:E  ='CEA Main'!B5   <- as written in B4
        values: B=1000, C=1000, D=1000, E=1000
    G  entered values: G=1000
[5] A="Relative risk for vaccine-preventable disease from meta-analyses, adjusted" | I="Higher vaccine efficacy"
    B:E  ='CEA Main'!B13   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.1151410144, C=0.1151410144, D=0.1151410144, E=0.1151410144
    F  =hyperlink("https://www.givewell.org/international/technical/programs/new-incentives#Vaccine_efficacy","See 'Does increased vaccination lead to reductions in disease?' section of report")   <- as written in F5  (pattern 2 of 3 in this row)
        values: F=See 'Does increased vaccination lead to …
    G  entered values: G=0.24
    H  =(1-average(B5:C5))/(1-G5)   <- as written in H5  (pattern 3 of 3 in this row)  fmt 0.0
        values: H=1.164288139
[6] A="Mortality from vaccine-preventable diseases for those without vaccination in North West Nigeria" | I="Lower probability of death"
    B:E  ='CEA Main'!B19   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.02736820984, C=0.02736820984, D=0.02736820984, E=0.02736820984
    F  =hyperlink("https://www.givewell.org/international/technical/programs/new-incentives#Prevalence","See 'What is the prevalence of vaccine-preventable disease and mortality in areas where New Incentives operates?' section of report")   <- as written in F6  (pattern 2 of 3 in this row)
        values: F=See 'What is the prevalence of vaccine-p…
    G  entered values: G=0.033  fmt 0.00%
    H  =average(B6:C6)/G6   <- as written in H6  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: H=0.829339692
[7] A="Increase in vaccination rates due to mCCTs, adjusted" | I="Lower effect size"
    B:E  ='CEA Main'!B23   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.07077168924, C=0.168, D=0.03229022808, E=0.072
    F  =hyperlink("https://www.givewell.org/international/technical/programs/new-incentives#Vaccination_rates","See 'Does New Incentives' program lead to increased vaccination?' section of report")   <- as written in F7  (pattern 2 of 3 in this row)
        values: F=See 'Does New Incentives' program lead t…
    G  entered values: G=0.22
    H  =average(B7:C7)/G7   <- as written in H7  (pattern 3 of 3 in this row)
        values: H=0.5426629301
[8] A="Units of value from child deaths averted in the cohort" | F="Calculation"
    B:E  ='CEA Main'!B27   <- as written in B8  fmt 0
        values: B=200.5237788, C=476.0094777, D=91.49080121, E=204.0040619
    G  entered values: G=645
[9] A="Units of value from additional benefits"
    B:E  ='CEA Main'!B36   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0
        values: B=90.61209271, C=164.2479494, D=36.25911219, E=66.33330612
    F  =hyperlink("https://www.givewell.org/international/technical/programs/new-incentives#Other_benefits","See 'What are the benefits beyond child mortality?' section of report")   <- as written in F9  (pattern 2 of 2 in this row)
        values: F=See 'What are the benefits beyond child …
    G  entered values: G=313
[10] A="Total units of value" | F="Calculation"
    B:E  ='CEA Main'!B39   <- as written in B10  fmt 0
        values: B=291.1358715, C=640.257427, D=127.7499134, E=270.337368
    G  entered values: G=957
[11] A="Total costs per cohort, with leveraging and funging" | I="Lower costs"
    B:E  ='CEA Main'!B54   <- as written in B11  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=16692.98895, C=18834.14147, D=6313.736348, E=8144.822988
    F  =hyperlink("https://www.givewell.org/international/technical/programs/new-incentives#How_much_does_it_cost","See 'How much does it cost?' section of report")   <- as written in F11  (pattern 2 of 3 in this row)
        values: F=See 'How much does it cost?' section of …
    G  entered values: G=29052  fmt "$"#,##0
    H  =G11/average(B11:C11)   <- as written in H11  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: H=1.635482498
[12] A="Total units of value per $100,000, with leveraging and funging" | F="Calculation"
    B:E  ='CEA Main'!B56   <- as written in B12  fmt #,##0
        values: B=1744.060769, C=3399.451087, D=2023.364714, E=3319.131286
    G  entered values: G=3295  fmt #,##0
[13] A="mCCTs vs. cash" | F="Calculation" | I="Overall 35% lower cost-effectiveness"
    B:E  ='CEA Main'!B57   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.069944095, C=9.882125254, D=5.881874168, E=9.648637459
    G  entered values: G=9.6
    H  =H5*H6*H7*H11   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.8569766336
[14] A="Total adjustment for additional benefits and negative or offsetting impacts"
    B:E  =InclusionExclusion!$M38-1   <- as written in B14  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.188, C=0.188, D=0.188, E=0.188
    F  =hyperlink("https://www.givewell.org/international/technical/programs/new-incentives#Additional_benefits_and_negative_or_offsetting_impacts","See 'Additional benefits and negative or offsetting impacts' section of report")   <- as written in F14  (pattern 2 of 2 in this row)
        values: F=See 'Additional benefits and negative or…
    G  entered values: G=0.19  fmt 0%
[15] A="Downside adjustments for organizational quality, risk of wastage, quality of monitoring and evaluation, confidence in funds being used for intended purpose" | F="Rough guess; have not modeled this out explicitly yet"
    B:E,G  entered values: B=-0.05, C=-0.05, D=-0.05, E=-0.05, G=-0.05  fmt 0%
[16] A="Total units of value per cohort, including additional benefits, negative or offsetting impacts, and downside adjustments" | F="Calculation"
    B:E  =B10*(1+B14)*(1+B15)   <- as written in B16  fmt 0
        values: B=328.5759445, C=722.5945322, D=144.1785523, E=305.1027535
    G  entered values: G=1080
[17] A="Total child death equivalents averted in cohort, including additional benefits, negative or offsetting impacts, and downside adjustments" | F="Calculation"
    B:E  =B16/'Moral weights'!$B11   <- as written in B17  fmt 0.00
        values: B=2.796391017, C=6.149740699, D=1.227051509, E=2.596619179
    G  entered values: G=9.19
[18] A="mCCTs vs. cash, including including additional benefits, negative or offsetting impacts, and downside adjustments" | F="Calculation"
    B:E  =B13*(1+B14)*(1+B15)   <- as written in B18  fmt 0.0
        values: B=5.721938906, C=11.15296656, D=6.638283186, E=10.88945224
    G  entered values: G=10.8
[19] A="Units of value generated per $100,000, GiveDirectly" [note] | F="Assumption"
    B  entered values: B=344  fmt 0
    C  =B19   <- as written in C19  fmt 0
        values: C=344
    G  entered values: G=344
    D:E  EMPTY (no value, no formula)
[20] A="Units of value per $100,000 spent, mCCTs, including things left out and downside adjustments" | F="Calculation"
    B:C  =B19*B18   <- as written in B20  fmt #,##0
        values: B=1968.346984, C=3836.620497
    G  entered values: G=3719  fmt #,##0
    D:E  EMPTY (no value, no formula)
[21] A="Cost per outcome as good as averting the death of a child under 5, including things left out and downside adjustments" | F="Calculation"
    B  =100000/(B20/'Moral weights'!B11)   <- as written in B21  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5969.47596
    C  =100000/(C20/'Moral weights'!B11)   <- as written in C21  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3062.591155
    G  entered values: G=3160  fmt "$"#,##0
    D:E  EMPTY (no value, no formula)
```
