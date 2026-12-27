# CEA Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This version is outdated. The most up-to-date version is here."
[2] A="This is a BOTEC of IRD's mCCT program. I've taken the New Incentives CEA and adjusted key parameters. Changed parameters are in light blue. Notes specify how parameters differ from mCCTs."
[3] B="High incentive" | D="Low incentive"
[4] B="Govt. pays for ZM (we fund mCCTs only) - Sindh province" | C="Govt. doesn't pay for ZM (i.e., we fund ZM and mCCTs) - Sindh province" | D="Govt. pays for ZM (we fund mCCTs only) - Sindh province" | E="Govt. doesn't pay for ZM (i.e., we fund ZM and mCCTs) - Sindh province" | F="Notes"
[5] A="Cohort" | F="Arbitrary"
    B  entered values: B=1000
    C:E  =$B5   <- as written in C5
        values: C=1000, D=1000, E=1000
[7] A="Relative risk for vaccine-preventable disease from meta-analyses" | F="Calculated based on weighted average of RR for each vaccine in schedule and that vaccine's contributions to all vaccine-preventable disease deaths. Smaller relative risk (vs. New Incentives), due to slight increase in efficacy from adding second dose of measles, adding in rotavirus, and higher share of deaths from diseases with more effective vaccines (e.g., measles)."
    B  ='Vaccine efficacy data'!$B$25   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.2609968911
    C:E  =$B7   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.2609968911, D=0.2609968911, E=0.2609968911
[8] A="Vaccine efficacy for vaccine-preventable disease from meta-analysis" | F="Calculation"
    B:E  =1-B7   <- as written in B8  fmt #,##0.00
        values: B=0.7390031089, C=0.7390031089, D=0.7390031089, E=0.7390031089
[9] A="Adjustment for lower vaccine efficacy in Pakistan (includes "biomarkers adjustment")" | F="Remove adjustment because do not have reason for concern about biomarkers and because mCCTs trial includes corroborating biomarkers evidence."
    B  ='Biomarkers adjustment'!B23   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1
    C:E  =$B9   <- as written in C9  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1, D=1, E=1
[10] A="Adjustment for all-cause mortality effect" | F="This is set so that each death averted from vaccine-preventable disease leads to 0.5 deaths due to non-vaccine preventable disease. (This is simialr to what we assume for SMC, for example.) Same value as for New Incentives."
    B  ='All-cause mortality'!C4   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.1375
    C:E  =$B10   <- as written in C10  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.1375, D=1.1375, E=1.1375
[11] A="Adjustment for coverage in trials" | F="I have not vetted individual studies to determine coverage (i.e., % receiving all doses); this is a rough guess. Same value as for New Incentives."
    B  =0.95   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.95
    C:E  =$B11   <- as written in C11  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.95, D=0.95, E=0.95
[12] A="Vaccine efficacy for vaccine-preventable disease from meta-analysis, adjusted" | F="Calculation"
    B:E  =B8*B9*B10/B11   <- as written in B12  fmt #,##0.00
        values: B=0.8848589856, C=0.8848589856, D=0.8848589856, E=0.8848589856
[13] A="Relative risk for vaccine-preventable disease from meta-analyses, adjusted" | F="Calculation."
    B:E  =1-B12   <- as written in B13  fmt #,##0.00
        values: B=0.1151410144, C=0.1151410144, D=0.1151410144, E=0.1151410144
[15] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children" | F="Calculated based primarily on IHME GBD data. Takes probability of death for children under 5 from vaccine-preventable diseases, accounting for deaths before vaccination and etiological fraction of certain pathogens. Lower (vs. New Incentives) due to fewer deaths from vaccine-preventable diseases."
    B  ='Probability of death'!H19   <- as written in B15  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.007535264656
    C:E  =$B15   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.007535264656, D=0.007535264656, E=0.007535264656
[16] A="Percent vaccinated in Pakistan during time of IHME data" | F="Higher than New Incentives. We want to estimate probability of death among unvaccinated, so this higher vaccination rate offsets the lower probability of death from vaccine-preventable diseases."
    B  ='Baseline vaccination coverage'!B26   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.818967665
    C:E  =$B16   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.818967665, D=0.818967665, E=0.818967665
[17] A="Probability of death from vaccine-preventable diseases for unvaccinated in Pakistan" | F="Calculation (see cell note for explanation of formula)" [note]
    B:E  =B15/((B16*B13)+(1-B16))   <- as written in B17  fmt 0.0%
        values: B=0.02736820984, C=0.02736820984, D=0.02736820984, E=0.02736820984
[18] A="Adjustment for higher/lower child mortality in Sindh" | F="Assume Sindh province has child mortality rates that are similar to Pakistan average. Lower than for New Incentives, where we estimate North West Nigeria has higher mortality than the average based on subnational data from GBD." [note]
    B:E  entered values: B=1, C=1, D=1, E=1  fmt #,##0.00
[19] A="Probabilty of death from vaccine-preventable diseases for unvaccinated in Sindh" | F="Calculation."
    B:E  =B17*B18   <- as written in B19  fmt 0.0%
        values: B=0.02736820984, C=0.02736820984, D=0.02736820984, E=0.02736820984
[21] A="Increase in vaccination rates due to mCCTs" | F="Effect size estimate comes from (1) effect size observed in trial plus some adjustments for how this would look at scale and (2) effect size we would expect based on New Incentives. Percentage point effect is lower for mCCTs (~0.10 in mCCTs [high incentive] vs. ~0.20 in New Incentives). This is driven by higher baseline vaccination rates (i.e., lower unvaccinated population left to incentivize). C…"
    B  ='Effect size summary'!B10   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.07077168924
    C,E  entered values: C=0.14, E=0.06  fmt 0.00
    D  ='Effect size summary'!C10   <- as written in D21  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.03229022808
[22] A="Increase in vaccination rates due to ZM" | F="Shot in the dark. I guess that going from no ZM to ZM+mCCTs has a 20% greater effect on vaccination rates than going from ZM to ZM+mCCTs."
    B:E  entered values: B=0, C=0.2, D=0, E=0.2  fmt 0%
[23] A="Increase in vaccination rates due to mCCTs, adjusted" | F="Calculation."
    B:E  =B21*(1+B22)   <- as written in B23  fmt 0.00
        values: B=0.07077168924, C=0.168, D=0.03229022808, E=0.072
[25] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" [note] | F="See cell note in column A"
    B:E  entered values: B=1, C=1, D=1, E=1  fmt 0%
[26] A="Child deaths averted in cohort" | F="Calculation"
    B:E  =B5*(1-B13)*B19*B23   <- as written in B26  fmt #,##0.00
        values: B=1.713878451, C=4.068457074, D=0.7819726599, E=1.74362446
[27] A="Units of value from child deaths averted in the cohort" | F="Calculation"
    B:E  =B26*'Moral weights'!$B2   <- as written in B27  fmt 0
        values: B=200.5237788, C=476.0094777, D=91.49080121, E=204.0040619
[28] A="Units of value from deaths averted for individuals older than 5" | F="Calculation"
    B:E  =B29*'Moral weights'!$B2   <- as written in B28  fmt #,##0
        values: B=18.21309095, C=43.23479222, D=8.309888702, E=18.52919667
[29] A="Deaths averted in cohort for individuals older than 5 (in terms of under-5 death equivalents)" | F="Calculation"
    B  =sum('Deaths at older age groups'!C22:E22)   <- as written in B29  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.155667444
    C:E  =$B29*(C26/$B26)   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.3695281387, D=0.07102468976, E=0.1583692023
[30] A="Units of value from development benefits per vaccinated infant" | F="Assume this is the same as New Incentives. I have not looked into this at all for mCCTs." [note]
    B:E  entered values: B=0.5, C=0.5, D=0.5, E=0.5  fmt #,##0.00
[31] A="Units of value from development benefits" | F="Calculation"
    B:E  =B30*B45   <- as written in B31  fmt #,##0
        values: B=35.38584462, C=84, D=16.14511404, E=36
[32] A="Deaths averted equivalent in cohort due to development benefits" | F="Calculation"
    B:E  =B31/'Moral weights'!$B2   <- as written in B32  fmt #,##0.00
        values: B=0.3024431164, C=0.7179487179, D=0.1379924277, E=0.3076923077
[33] A="Units of value from consumption benefits per vaccination paid by mCCTs" | F="Assume this is the same as New Incentives. I have not looked into this at all for mCCTs." [note]
    B:C  entered values: B=0.0416, C=0.0416  fmt #,##0.00
    D:E  =B33/3   <- as written in D33  fmt #,##0.00
        values: D=0.01386666667, E=0.01386666667
[34] A="Units of value from consumption benefits" | F="Calculation"
    B:E  =B33*B44   <- as written in B34  fmt 0.00
        values: B=37.01315714, C=37.01315714, D=11.80410945, E=11.80410945
[35] A="Deaths averted equivalent in cohort due to consumption benefits" | F="Calculation"
    B:E  =B34/'Moral weights'!$B2   <- as written in B35  fmt 0.00
        values: B=0.3163517704, C=0.3163517704, D=0.1008898244, E=0.1008898244
[36] A="Units of value from additional benefits" | F="Calculation"
    B:E  =B28+B31+B34   <- as written in B36  fmt 0.0000
        values: B=90.61209271, C=164.2479494, D=36.25911219, E=66.33330612
[37] A="Additional benefits in terms of child deaths averted" | F="Calculation"
    B:E  =B36/'Moral weights'!$B2   <- as written in B37  fmt 0.00
        values: B=0.7744623309, C=1.403828627, D=0.3099069418, E=0.5669513343
[39] A="Total units of value" | F="Calculation"
    B:E  =B27+B36   <- as written in B39  fmt #,##0.0
        values: B=291.1358715, C=640.257427, D=127.7499134, E=270.337368
[40] A="Total child death equivalents averted in cohort" | F="Calculation"
    B:E  =B26+B37   <- as written in B40  fmt #,##0.00
        values: B=2.488340782, C=5.472285701, D=1.091879602, E=2.310575795
[42] A="Percent of infants who would have been vaccinated without mCCTs" | F="Based on 2019 vaccine coverage from UNICEF. Higher than New Incentives (48%)."
    B  ='Baseline vaccination coverage'!B26   <- as written in B42  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.818967665
    C,E  =B42-(C23-B23)   <- as written in C42  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.7217393543, E=0.7792578931
    D  ='Baseline vaccination coverage'!B26   <- as written in D42  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.818967665
[43] A="Percent of those vaccinated who are enrolled in mCCTs" | F="Assume some share of those vaccinated got vaccinated outside of incentive program (e.g., mop-up campaigns). This is same value as New Incentives. I have not looked into this at all for mCCTs."
    B:E  entered values: B=1, C=1, D=1, E=1  fmt #,##0.00
[44] A="Number of vaccinations paid for by mCCTs" | F="Calculation"
    B:E  =B5*(B42+B23)*B43   <- as written in B44  fmt #,##0
        values: B=889.7393543, C=889.7393543, D=851.2578931, E=851.2578931
[45] A="Number of infants counterfactually vaccinated" | F="Calculation"
    B:E  =B5*B23   <- as written in B45  fmt #,##0
        values: B=70.77168924, C=168, D=32.29022808, E=72
[46] A="Cost of the program per enrolled infant (nominal USD), mCCTs" | F="Includes costs of mCCTs per infant enrolled. Add cost of ZM per infant in second scenario. Costs from IRD."
    B,D  =Costs!B8   <- as written in B46  fmt "$"#,##0.00
        values: B=16.47058824, D=6.470588235
    C,E  entered values: C=18.24, E=8.24  fmt "$"#,##0.00
[47] A="Government cost for additional full immunization" | F="Assume this is the same as New Incentives. I have not looked into this at all for mCCTs." [note]
    B:E  entered values: B=20.04, C=20.04, D=20.04, E=20.04  fmt "$"#,##0.00
[48] A="Gavi cost per additional full immunization" | F="Assume this is the same as New Incentives. I have not looked into this at all for mCCTs." [note]
    B:E  entered values: B=6.45, C=6.45, D=6.45, E=6.45  fmt "$"#,##0.00
[49] A="Total costs to mCCTs per cohort" | F="Calculation"
    B:E  =B46*B44   <- as written in B49  fmt "$"#,##0
        values: B=14654.53054, C=16228.84582, D=5508.139308, E=7014.365039
[50] A="Total marginal costs to government per cohort (i.e., from additional infants induced to vaccinate)" | F="Calculation"
    B:E  =B47*B45   <- as written in B50  fmt "$"#,##0
        values: B=1418.264652, C=3366.72, D=647.0961707, E=1442.88
[51] A="Total marginal costs to Gavi per cohort (i.e., from additional infants induced to vaccinate)" | F="Calculation"
    B:E  =B48*B45   <- as written in B51  fmt "$"#,##0
        values: B=456.4773956, C=1083.6, D=208.2719711, E=464.4
[52] A="Total costs per cohort" | F="Calculation"
    B:E  =B49+B50+B51   <- as written in B52  fmt "$"#,##0
        values: B=16529.27259, C=20679.16582, D=6363.50745, E=8921.645039
[53] A="Leveraging and funging adjustment" | F="Assume parameters for L/F adjustments are the same as New Incentives. I have not looked into this at all for mCCTs." [note]
    B:E  =Leveragefunging!B87   <- as written in B53  fmt #,##0.00
        values: B=0.9901925075, C=1.097961691, D=1.007882987, E=1.095376174
[54] A="Total costs per cohort, with leveraging and funging" | F="Calculation."
    B:E  =B52/B53   <- as written in B54  fmt "$"#,##0
        values: B=16692.98895, C=18834.14147, D=6313.736348, E=8144.822988
[56] A="Units of value per $100,000" | F="Calculation"
    B:E  =(B39/B54)*100000   <- as written in B56  fmt #,##0
        values: B=1744.060769, C=3399.451087, D=2023.364714, E=3319.131286
[57] A="mCCTs vs. cash" | F="Calculation"
    B:E  =B56/344   <- as written in B57  fmt 0.0
        values: B=5.069944095, C=9.882125254, D=5.881874168, E=9.648637459
[58] A="mCCTs vs. cash, including including additional benefits, negative or offsetting impacts, and downside adjustments" | F="See "CEA Summary""
    B:E  ='CEA Summary'!B18   <- as written in B58  fmt 0.0
        values: B=5.721938906, C=11.15296656, D=6.638283186, E=10.88945224
[60] A="Overall"
[61] A="% of effect from under-5 deaths"
    B:E  =B27/B$39   <- as written in B61  fmt 0%
        values: B=0.6887635582, C=0.7434657648, D=0.7161711407, E=0.7546276839
[62] A="% of effect from over 5 deaths"
    B:E  =B28/B$39   <- as written in B62  fmt 0%
        values: B=0.06255873197, C=0.0675272014, D=0.06504809656, E=0.06854101157
[63] A="% of effect from development benefits"
    B:E  =B31/B$39   <- as written in B63  fmt 0%
        values: B=0.1215440902, C=0.1311972286, D=0.1263806261, E=0.1331669398
[64] A="% of effect from consumption benefits"
    B:E  =B34/B$39   <- as written in B64  fmt 0%
        values: B=0.1271336196, C=0.0578098052, D=0.09240013662, E=0.04366436479
[66] A="ACM"
[67] A="ACM effect"
    B:E  ='All-cause mortality'!$C16   <- as written in B67  fmt 0.00
        values: B=0.4994023467, C=0.4994023467, D=0.4994023467, E=0.4994023467
```
