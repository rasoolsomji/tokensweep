# CEA Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | B="High coverage districts" | C="Low coverage districts" | D="Notes"
[3] A="Cohort size and incentive amounts"
[4] A="Full cohort of those eligible for the program" | D="Arbitrary"
    B  entered values: B=1000  fmt #,##0
    C  =$B4   <- as written in C4  fmt #,##0
        values: C=1000
[5] A="Percent of cohort in each group" | D="We calculate the proportion of infants eligible for IRD's mCCT program that resides in districts with high baseline vaccination coverage vs. low baseline coverage. IRD plans to provide incentives for vaccination in "high risk" districts (which have lower baseline vaccination coverage rates) and not in "low risk" districts (which have higher baseline vaccination rates)."
    B  =1-C5   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5216718776
    C  =('Baseline vaccination coverage i'!C37*Costs!C25)/(((1-'Baseline vaccination coverage i'!C37)*Costs!B25)+('Baseline vaccination coverage i'!C37*Costs!C25))   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4783281224
[6] A="Incentive amount per visit (USD, grant period)" | D="In March 2023, IRD started disbursing 275 PKR at each visit. Based on our discussions with IRD, it doesn't plan to change the amount through year 6 of the program. The estimated average exchange rate over the course of the grant period Oct 2025 - Sep 2027 would be around 303.5 (PKR per USD)"
    B  entered values: B=0  fmt "$"#,##0.00
    C  =275/303.5   <- as written in C6  fmt "$"#,##0.00
        values: C=0.9060955519
[7] A="Cohort in each group" | D="Calculation"
    B:C  =B4*B5   <- as written in B7  fmt #,##0
        values: B=521.6718776, C=478.3281224
[9] A="Vaccine efficacy"
[10] A="Vaccine efficacy for vaccine-preventable disease from meta-analyses" | D="Calculated based on weighted average of RR for each vaccine in schedule and that vaccine's contributions to all vaccine-preventable disease deaths. See "Vaccine efficacy and deaths among unvaccinated" tab for details."
    B  ='Vaccine efficacy and deaths amo'!B52   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.7106530371
    C  =$B10   <- as written in C10  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.7106530371
[11] A="Adjustment for lower vaccine efficacy in Pakistan (includes "biomarkers adjustment")" | D="IRD shared unpublished data it collects on cold chain functionality, indicating fridges were found not to be functional in roughly 27% of data collected. We believe cold chain to be one of the main drivers of vaccine efficacy. We judge this data to provide some evidence of cold chain malfunction in the intervention areas, and therefore apply an additional 5% downward adjustment to the 94% efficacy…"
    B  =Biomarkers!B14*0.95   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.8951427519
    C  =$B$11   <- as written in C11  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.8951427519
[12] A="Adjustment for coverage in trials" | D="Rough guess."
    B  entered values: B=0.95  fmt #,##0.00
    C  =$B12   <- as written in C12  fmt #,##0.00
        values: C=0.95
[13] A="Vaccine efficacy for vaccine-preventable disease from meta-analysis, adjusted" | D="Calculation"
    B:C  =B10*B11/B12   <- as written in B13  fmt #,##0.00
        values: B=0.669616753, C=0.669616753
[15] A="Deaths from vaccine-preventable disease"
[16] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children in Sindh" | D="Calculated based primarily on IHME GBD data. Takes probability of death for children under 5 from vaccine-preventable diseases, accounting for deaths before vaccination and etiological fraction of certain pathogens. We assume this value from IHME includes both vaccinated and unvaccinated children. See "Probability of death" tab for details. Assume Sindh is in line with Pakistan average."
    B  ='Probability of death'!H19   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.00555292267
    C  =$B16   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.00555292267
[17] A="Percent vaccinated at time of IHME data in Sindh" | D="Calculated based on coverage of different vaccines (BCG, DTP1, etc.), weighted by their contribution to deaths from vaccine-preventable diseases. We use Sindh-wide estimates because the probability of death data we use are assumed to be the same as Sindh-wide average. See "Vaccine efficacy and deaths among unvaccinated" tab for details." [note]
    B  ='Vaccine efficacy and deaths amo'!B53   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.7672404074
    C  =$B17   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.7672404074
[18] A="Probability of death from vaccine-preventable diseases for unvaccinated" | D="Calculation (see cell note for explanation of formula)" [note]
    B:C  =B16/((B17*(1-B13))+(1-B17))   <- as written in B18  fmt 0.0%
        values: B=0.0114200575, C=0.0114200575
[19] A="Adjustment for higher/lower child mortality in Sindh/targeted area among unvaccinated" | D="Rough guess. We assume the child mortality rate is higher in low-coverage districts, which may have lower overall health beyond vaccine access. For low-coverage districts, we use an adjustment similar to the adjustment we used for child mortality rates in North West Nigeria in the previous version of our New Incentives CEA. These values are set so that average (weighted by population) is 1 across …"
    B  =(1-C19*C5)/(1-C5)   <- as written in B19  fmt #,##0.00
        values: B=0.8166172481
    C  entered values: C=1.2  fmt #,##0.00
[20] A="Adjustment for all-cause mortality effect" | D="We assume that .75 deaths from non-vaccine-preventable disease are averted for every death averted from vaccine-preventable disease. (This is similar to what we assume in our CEA for New Incentives here.) This is based on evidence that reductions in all-cause mortality from some vaccines are larger than what would be expected based on reductions in deaths due to vaccine-preventable diseases alone."
    B  entered values: B=0.75  fmt #,##0.00
    C  =$B$20   <- as written in C20  fmt 0.00
        values: C=0.75
[21] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated" | D="Calculation"
    B:C  =B18*B19*(1+B20)   <- as written in B21  fmt 0.0%
        values: B=0.01632017787, C=0.02398212074
[23] A="Effect of program on vaccination rates"
[24] A="Increase in vaccination rates from ZM, excluding mCCTs (percentage points), weighted by vaccines' contributions to deaths" | D="Effect size based on the Chandir et al. 2022 trial. See "Effect size - ZM" tab for details." [note]
    B:C  ='Effect size - ZM'!B2   <- as written in B24  fmt 0.0%
        values: B=0.03109990004, C=0.03945898105
[25] A="Increase in vaccination rates due to mCCTs (percentage points), weighted by vaccines' contribution to deaths" | D="Effect size estimate comes from (1) effect size observed in Korangi trial plus some adjustments for how this would look at scale, (2) effect size we would expect based on New Incentives, and (3) preliminary results of the UChicago evaluation. We have high uncertainty about this parameter. See "Effect size - mCCTs" tab for details." [note]
    B:C  ='Effect size - mCCTs'!B3   <- as written in B25  fmt 0.0%
        values: B=0, C=0.09702022412
[26] A="Total increase in vaccination rates due to ZM and mCCTs (percentage points), weighted by vaccines' contribution to deaths" | D="Calculation"
    B:C  =B24+B25   <- as written in B26  fmt 0.000
        values: B=0.03109990004, C=0.1364792052
[28] A="Benefits from child deaths averted"
[29] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" | D="Assumption" [note]
    B  entered values: B=1  fmt 0%
    C  =$B29   <- as written in C29  fmt 0%
        values: C=1
[30] A="Child deaths averted in cohort" | D="Calculation"
    B:C  =B7*B26*B13*B21*B29   <- as written in B30  fmt #,##0.00
        values: B=0.1772995432, C=1.04834999
[31] A="Units of value from child deaths averted in the cohort" | D="Calculation"
    B:C  =B30*'Moral weights'!$B2   <- as written in B31  fmt 0.0
        values: B=20.56674701, C=121.6085989
[33] A="Additional benefits"
[34] A="Units of value from deaths averted for individuals older than 5" | D="See "Deaths at older age groups" tab."
    B:C  ='Deaths at older age groups'!B46   <- as written in B34  fmt #,##0.0
        values: B=4.601127025, C=27.20588776
[35] A="Units of value from development benefits per counterfactually vaccinated infant" | D="We benchmark development benefits based on New Incentives. See "Development benefits" tab."
    B:C  ='Development benefits'!B6   <- as written in B35  fmt #,##0.00
        values: B=0.3361116397, C=0.4939082154
[36] A="Units of value from development benefits" | D="Calculation"
    B:C  =B35*B7*B26   <- as written in B36  fmt #,##0.0
        values: B=5.453056167, C=32.24323806
[37] A="Units of value from consumption benefits per vaccination paid by mCCTs" | D="We benchmark consumption benefits based on New Incentives. See "Consumption benefits" tab."
    B:C  ='Consumption benefits'!B13   <- as written in B37  fmt #,##0.00
        values: B=0, C=0.02017998534
[38] A="Units of value from consumption benefits" | D="Calculation"
    B:C  =B37*B7*Costs!B13   <- as written in B38  fmt 0.00
        values: B=0, C=5.136532416
[39] A="Units of value from additional benefits" | D="Calculation"
    B:C  =B34+B36+B38   <- as written in B39  fmt 0.0
        values: B=10.05418319, C=64.58565823
[41] A="Benefits from inclusion/exclusion and downside adjustments"
[42] A="Total adjustment for additional benefits and negative or offsetting impacts" | D="This captures additional benefits and negative or offsetting impacts we haven't included in the model elsewhere. We assume similar values as we do for New Incentives. We may revise these with further work. See "Inclusion/exclusion" tab for details."
    B:C  =InclusionExclusion!$M39-1   <- as written in B42  fmt 0%
        values: B=0.223, C=0.223
[43] A="Downside adjustments for organizational quality, risk of wastage, quality of monitoring and evaluation, confidence in funds being used for intended purpose" | D="We assume similar values as we do for New Incentives. We may revise these with further work."
    B  entered values: B=-0.07  fmt 0%
    C  =$B43   <- as written in C43  fmt 0%
        values: C=-0.07
[45] A="Total units of value" | D="Calculation"
    B:C  =(B31+B39)*(1+B42)*(1+B43)   <- as written in B45  fmt #,##0
        values: B=34.82793981, C=211.7754861
[47] A="Costs"
[48] A="Unweighted increase in vaccination rate from ZM and mCCTs" | D="Calculation. We use unweighted for costs, since the cost is the same for each vaccine in the sequence."
    B:C  =average('Effect size - mCCTs'!B58:B63)+average('Effect size - ZM'!B20:B25)   <- as written in B48  fmt #,##0.00
        values: B=0.04260350952, C=0.1313192323
[49] A="Number of infants counterfactually vaccinated" | D="Calculation"
    B:C  =B7*B48   <- as written in B49  fmt #,##0
        values: B=22.2250528, C=62.81368183
[50] A="Cost of the program per eligible infant (current USD), mCCTs" | D="We include incentive costs plus other costs to add mCCTs on top of ZM platform and cost of ZM platform itself, based on conversation with IRD. See "Costs" tab."
    B:C  =Costs!B31   <- as written in B50  fmt "$"#,##0.00
        values: B=2.824339887, C=11.16482418
[51] A="Government cost for additional full immunization" | D="See "Costs" tab."
    B  =Costs!B53   <- as written in B51  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=16.28676148
    C  =$B51   <- as written in C51  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=16.28676148
[52] A="Gavi cost per additional full immunization" | D="See "Costs" tab."
    B  =Costs!B54   <- as written in B52  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=19.90604181
    C  =$B52   <- as written in C52  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=19.90604181
[53] A="Total costs to IRD per cohort" | D="Calculation"
    B:C  =B50*B7   <- as written in B53  fmt "$"#,##0
        values: B=1473.378692, C=5340.449389
[54] A="Total marginal costs to government per cohort (i.e., from additional infants induced to vaccinate)" | D="Calculation"
    B:C  =B51*B49   <- as written in B54  fmt "$"#,##0
        values: B=361.9741338, C=1023.031453
[55] A="Total marginal costs to Gavi per cohort (i.e., from additional infants induced to vaccinate)" | D="Calculation"
    B:C  =B52*B49   <- as written in B55  fmt "$"#,##0
        values: B=442.4128302, C=1250.371776
[56] A="Total costs per cohort" | D="Calculation"
    B:C  =B53+B54+B55   <- as written in B56  fmt "$"#,##0
        values: B=2277.765656, C=7613.852619
[58] A="Costs to IRD of SMS program" | D="These are rough, internal calculations that have not yet been vetted. They are based on our estimations of the effects of SMS reminders for perinatal health, which are still a work in progress."
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1BifLaK0cHs-ku-85By14thRnaeBWZyLMxC_pzdhY1kA/edit#gid=125846822","BOTEC!C52")   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=16.34242563
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1BifLaK0cHs-ku-85By14thRnaeBWZyLMxC_pzdhY1kA/edit#gid=125846822","BOTEC!d52")   <- Google-only formula recovered from the export wrapper, as in C58; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=7.804738896
[59] A="Total costs to IRD per cohort, with SMS" | D="Calculation"
    B:C  =B58+B53   <- as written in B59  fmt "$"#,##0
        values: B=1489.721118, C=5348.254128
[61] A="Cost effectiveness"
[62] A="Units of value generated per dollar spent, before accounting for leverage/funging" | D="Calculation"
    B:C  =B45/B53   <- as written in B62  fmt #,##0.0000
        values: B=0.02363814544, C=0.03965499355
[63] A="Units of value generated per dollar spent on GiveDirectly's cash transfer program" | D="From our 2023 cost-effectiveness analysis"
    B:C  entered values: B=0.00335, C=0.00335  fmt #,##0.00000
[64] A="Cost effectiveness (in multiples of cash transfers), before leverage/funging, by group" | D="Calculation"
    B:C  =B62/B63   <- as written in B64  fmt #,##0.0
        values: B=7.056162817, C=11.83731151
[65] A="Cost effectiveness (in multiples of cash transfers), before leverage/funging - overall" | D="Calculation"
    C  =sum(B45:C45)/sum(B53:C53)/C63   <- as written in C65  fmt #,##0.0
        values: C=10.80346643
[66] A="Total units of value generated, after accounting for leverage/funging" | D="Calculation"
    B:C  =LeverageFunging!B118   <- as written in B66  fmt #,##0.0
        values: B=26.53196946, C=184.9492121
[67] A="Cost effectiveness (in multiples of cash transfers), after accounting for leverage/funging, by group" | D="Calculation"
    B:C  =LeverageFunging!B121   <- as written in B67  fmt #,##0.0
        values: B=5.375393934, C=10.33784163
[68] A="Cost effectiveness (in multiples of cash transfers), after leverage/funging - overall" | D="Calculation"
    C  =LeverageFunging!B123   <- as written in C68  fmt #,##0.0
        values: C=9.264793619
[69] A="% change in cost-effectiveness due to leverage/funging" | D="Calculation"
    C  =(C68-C65)/C65   <- as written in C69  fmt 0%
        values: C=-0.1424239918
[71] A="Total units of value generated by SMS program, after leverage/funging" | D="These are rough, internal calculations that have not yet been vetted. They are based on our estimations of the effects of SMS reminders for perinatal health, which are still a work in progress."
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1BifLaK0cHs-ku-85By14thRnaeBWZyLMxC_pzdhY1kA/edit#gid=125846822","BOTEC!C283")   <- Google-only formula recovered from the export wrapper, as in B71; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=11.70854658
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1BifLaK0cHs-ku-85By14thRnaeBWZyLMxC_pzdhY1kA/edit#gid=125846822","BOTEC!d283")   <- Google-only formula recovered from the export wrapper, as in C71; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5.591712698
[72] A="Total units of value generated after leverage/funging, IRD program with SMS" | D="Calculation"
    B:C  =sum(B66,B71)   <- as written in B72  fmt #,##0
        values: B=38.24051604, C=190.5409248
[73] A="Adjustment for benefits from additional programs layered onto ZM platform" | D="Subjective guess"
    B:C  entered values: B=1.2, C=1.2  fmt 0%
[74] A="Total units of value generated after leverage/funging, IRD program with full components" | D="Calculation"
    B:C  =B72*B73   <- as written in B74  fmt #,##0
        values: B=45.88861925, C=228.6491098
[75] A="Cost effectiveness (in multiples of cash transfers) of IRD program with full components, by group" | D="Calculation"
    B:C  =B74/B59/B63   <- as written in B75  fmt #,##0.0
        values: B=9.195073586, C=12.7618217
[77] A="Cost effectiveness (in multiples of cash transfers) of IRD program with full components" | D="Calculation"
    C  =sum(B74:C74)/sum(B59:C59)/C63   <- as written in C77  fmt #,##0.0
        values: C=11.98477005
[79] A="Additional Calculations"
[80] A="Breakdown of benefits by program component"
[81] A="Value from mCCTs + ZM immunization reminders"
    B  =(B66+C66)/(B72+C72)/B73   <- as written in B81  fmt 0%
        values: B=0.7703173707
[82] A="Value from SMS reminders for antenatal cara (ANC), postnatal care (PNC) and breastfeeding"
    B  =(B71+C71)/(B72+C72)/B73   <- as written in B82  fmt 0%
        values: B=0.06301596265
[83] A="Value from additional programs to be layered onto ZM platform"
    B  =sum(B81:B82)*0.2   <- as written in B83  fmt 0%
        values: B=0.1666666667
[84]
    B  =sum(B81:B83)   <- as written in B84  fmt 0.0%
        values: B=1
[85] A="For reference only - vaccinations can be effective at preventing child deaths in Sindh"
    B:C  =(B13*B21)   <- as written in B85  fmt 0.00%
        values: B=0.01092826451, C=0.01605882982
[86] A="For reference only - organization cost per additional child vaccinated"
    B:C  =B53/B49   <- as written in B86  fmt "$"#,##0
        values: B=66.29359692, C=85.02048015
[87] A="For reference only - cost per under 5 life saved mCCTs + ZM immunization reminders"
    C  =SUM(B53:C53)/(SUM(B30:C30)*(1+C42)*(1+C43)*(1+C69))   <- as written in C87  fmt "$"#,##0
        values: C=5699.579809
[88] A="For reference only - cost per life saved mCCTs + ZM immunization reminders"
    C  =SUM(B53:C53)/( SUM(B30:C30,'Deaths at older age groups'!B48:C48)*(1+C42)*(1+C43)*(1+C69))   <- as written in C88  fmt "$"#,##0
        values: C=4461.8954
```
