# CEA Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Group:" | B="High coverage districts" | C="Low coverage districts" | D="Notes"
[3] A="Cohort size and incentive amounts"
[4] A="Full cohort of those eligible for the program" | D="Arbitrary"
    B  entered values: B=1000  fmt #,##0
    C  =$B4   <- as written in C4  fmt #,##0
        values: C=1000
[5] A="Percent of cohort in each group" | D="We calculate the proportion of the birth cohort in Sindh eligible for IRD's mCCT program that resides in districts with high baseline vaccination coverage vs. low baseline coverage. In our cost-effectiveness analysis, the children in high-coverage districts only benefit from ZM, while the children in low-coverage districts benefit from both ZM and IRD's mCCT program. This is because IRD will only …"
    B  =1-C5   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.676784457
    C  =('Baseline vaccination coverage i'!C37*Costs!C25)/(((1-'Baseline vaccination coverage i'!C37)*Costs!B25)+('Baseline vaccination coverage i'!C37*Costs!C25))   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.323215543
[6] A="Incentive amount per visit (current USD)" | D="No incentive in high coverage. 200 PKR in low coverage." [note]
    B:C  entered values: B=0, C=1.26  fmt "$"#,##0.00
[7] A="Cohort in each group" | D="Calculation"
    B:C  =B4*B5   <- as written in B7  fmt #,##0
        values: B=676.784457, C=323.215543
[9] A="Vaccine efficacy"
[10] A="Vaccine efficacy for vaccine-preventable disease from meta-analyses" | D="Calculated based on weighted average of RR for each vaccine in schedule and that vaccine's contributions to all vaccine-preventable disease deaths. See "Vaccine efficacy and deaths among unvaccinated" tab for details."
    B  ='Vaccine efficacy and deaths amo'!B52   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.7106530371
    C  =$B10   <- as written in C10  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.7106530371
[11] A="Adjustment for lower vaccine efficacy in Pakistan (includes "biomarkers adjustment")" | D="We include a smaller adjustment, compared to New Incentives, because we do not have reason for concern about biomarkers and because mCCTs trial includes corroborating biomarkers evidence."
    B  =Biomarkers!B16   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9422555283
    C  =$B$11   <- as written in C11  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.9422555283
[12] A="Adjustment for all-cause mortality effect" | D="Set so that 0.5 deaths from non-vaccine-preventable disease are averted for every death averted from vaccine-preventable disease. (This is similar to what we assume in our CEA for New Incentives.) This is based on evidence that reductions in all-cause mortality from some vaccines are larger than what would be expected based on reductions in deaths due to vaccine-preventable diseases alone."
    B  ='All-cause mortality'!B9   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1.180731931
    C  =$B$12   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=1.180731931
[13] A="Adjustment for coverage in trials" | D="Rough guess."
    B  entered values: B=0.95  fmt #,##0.00
    C  =$B13   <- as written in C13  fmt #,##0.00
        values: C=0.95
[14] A="Vaccine efficacy for vaccine-preventable disease from meta-analysis, adjusted" | D="Calculation"
    B:C  =B10*B11*B12/B13   <- as written in B14  fmt #,##0.00
        values: B=0.832250402, C=0.832250402
[16] A="Deaths from vaccine-preventable disease"
[17] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children in Sindh" | D="Calculated based primarily on IHME GBD data. Takes probability of death for children under 5 from vaccine-preventable diseases, accounting for deaths before vaccination and etiological fraction of certain pathogens. We assume this value from IHME includes both vaccinated and unvaccinated children. See "Probability of death" tab for details. Assume Sindh is in line with Pakistan average."
    B  ='Probability of death'!H19   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.00555292267
    C  =$B17   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.00555292267
[18] A="Percent vaccinated at time of IHME data in Sindh" | D="Calculated based on coverage of different vaccines (BCG, DTP1, etc.), weighted by their contribution to deaths from vaccine-preventable diseases. We use Sindh-wide estimates because the probability of death data we use are assumed to be the same as Sindh-wide average. See "Vaccine efficacy and deaths among unvaccinated" tab for details." [note]
    B  ='Vaccine efficacy and deaths amo'!B53   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.7672404074
    C  =$B18   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.7672404074
[19] A="Probability of death from vaccine-preventable diseases for unvaccinated" | D="Calculation (see cell note for explanation of formula)" [note]
    B:C  =B17/((B18*(1-B14))+(1-B18))   <- as written in B19  fmt 0.0%
        values: B=0.01536231764, C=0.01536231764
[20] A="Adjustment for higher/lower child mortality in Sindh/targeted area among unvaccinated" | D="Rough guess. We assume the child mortality rate is higher in low-coverage districts, which may have lower overall health beyond vaccine access. For low-coverage districts, we use an adjustment similar to the adjustment we used for child mortality rates in North West Nigeria in our New Incentives CEA. These values are set so that average (weighted by population) is 1 across districts."
    B  =(1-C20*C5)/(1-C5)   <- as written in B20  fmt #,##0.00
        values: B=0.9044849391
    C  entered values: C=1.2  fmt #,##0.00
[21] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated" | D="Calculation"
    B:C  =B19*B20   <- as written in B21  fmt 0.0%
        values: B=0.01389498493, C=0.01843478117
[23] A="Effect of program on vaccination rates"
[24] A="Increase in vaccination rates from ZM, excluding mCCTs (percentage points), weighted by vaccines' contributions to deaths" | D="Effect size based on the trial."
    B:C  entered values: B=0.02032291337, C=0.02608629452  fmt 0.0%
[25] A="Increase in vaccination rates due to mCCTs (percentage points), weighted by vaccines' contribution to deaths" | D="Effect size estimate comes from (1) effect size observed in trial plus some adjustments for how this would look at scale and (2) effect size we would expect based on New Incentives. We have high uncertainty about this parameter."
    B:C  entered values: B=0, C=0.08818792798  fmt 0.0%
[26] A="Total increase in vaccination rates due to ZM and mCCTs (percentage points), weighted by vaccines' contribution to deaths" | D="Calculation"
    B:C  =B24+B25   <- as written in B26  fmt 0.000
        values: B=0.02032291337, C=0.1142742225
[28] A="Benefits from child deaths averted"
[29] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" | D="Assumption" [note]
    B  entered values: B=1  fmt 0%
    C  =$B29   <- as written in C29  fmt 0%
        values: C=1
[30] A="Child deaths averted in cohort" | D="Calculation"
    B:C  =B7*B14*B21*B26*B29   <- as written in B30  fmt #,##0.00
        values: B=0.1590554065, C=0.5666729897
[31] A="Units of value from child deaths averted in the cohort" | D="Calculation"
    B:C  =B30*'Moral weights'!$B2   <- as written in B31  fmt 0.0
        values: B=18.60948256, C=66.30073979
[33] A="Additional benefits"
[34] A="Units of value from deaths averted for individuals older than 5" | D="See "Deaths at older age groups" tab."
    B:C  ='Deaths at older age groups'!B51   <- as written in B34  fmt #,##0.00
        values: B=5.856261844, C=20.86433577
[35] A="Units of value from development benefits per counterfactually vaccinated infant" | D="We benchmark development benefits based on New Incentives. See "Development benefits" tab."
    B:C  ='Development benefits'!B6   <- as written in B35  fmt #,##0.00
        values: B=0.2291040755, C=0.3039574002
[36] A="Units of value from development benefits" | D="Calculation"
    B:C  =B35*B7*B26   <- as written in B36  fmt #,##0.0
        values: B=3.151150582, C=11.22672885
[37] A="Units of value from consumption benefits per vaccination paid by mCCTs" | D="We benchmark consumption benefits based on New Incentives. See "Consumption benefits" tab."
    B:C  ='Consumption benefits'!B13   <- as written in B37  fmt #,##0.00
        values: B=0, C=0.02411274186
[38] A="Units of value from consumption benefits" | D="Calculation"
    B:C  =B37*B7*Costs!B13   <- as written in B38  fmt 0.00
        values: B=0, C=4.305988821
[39] A="Units of value from additional benefits" | D="Calculation"
    B:C  =B34+B36+B38   <- as written in B39  fmt 0.0
        values: B=9.007412426, C=36.39705344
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
        values: B=31.41118019, C=116.807443
[47] A="Costs"
[48] A="Unweighted increase in vaccination rate from ZM and mCCTs" | D="Calculation. We use unweighted for costs, since the cost is the same for each vaccine in the sequence."
    B:C  entered values: B=0.03365971535, C=0.124809354  fmt #,##0.00
[49] A="Number of infants counterfactually vaccinated" | D="Calculation"
    B:C  =B7*B48   <- as written in B49  fmt #,##0
        values: B=22.78037218, C=40.34032314
[50] A="Cost of the program per eligible infant (current USD), mCCTs" | D="We include incentive costs plus other costs to add mCCTs on top of ZM platform and cost of ZM platform itself, based on conversation with IRD. See "Costs" tab."
    B:C  =Costs!B31   <- as written in B50  fmt "$"#,##0.00
        values: B=1.253844989, C=9.504873186
[51] A="Government cost for additional full immunization" | D="See "Costs" tab."
    B  =Costs!B51   <- as written in B51  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=16.28676148
    C  =$B51   <- as written in C51  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=16.28676148
[52] A="Gavi cost per additional full immunization" | D="See "Costs" tab."
    B  =Costs!B52   <- as written in B52  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=19.90604181
    C  =$B52   <- as written in C52  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=19.90604181
[53] A="Total costs to IRD per cohort" | D="Calculation"
    B:C  =B50*B7   <- as written in B53  fmt "$"#,##0
        values: B=848.5827997, C=3072.122748
[54] A="Total marginal costs to government per cohort (i.e., from additional infants induced to vaccinate)" | D="Calculation"
    B:C  =B51*B49   <- as written in B54  fmt "$"#,##0
        values: B=371.018488, C=657.0132208
[55] A="Total marginal costs to Gavi per cohort (i.e., from additional infants induced to vaccinate)" | D="Calculation"
    B:C  =B52*B49   <- as written in B55  fmt "$"#,##0
        values: B=453.4670409, C=803.0161588
[56] A="Total costs per cohort" | D="Calculation"
    B:C  =B53+B54+B55   <- as written in B56  fmt "$"#,##0
        values: B=1673.068329, C=4532.152128
[58] A="Cost effectiveness"
[59] A="Units of value generated per dollar spent, before accounting for leverage/funging" | D="Calculation"
    B:C  =B45/B56   <- as written in B59  fmt #,##0.0000
        values: B=0.01877459495, C=0.02577306316
[60] A="Total units of value from GiveDirectly's cash transfer program generated per dollar" [note]
    B  entered values: B=0.00344  fmt #,##0.00000
[61] A="Cost effectiveness (in multiples of cash transfers), before leverage/funging, by group" | D="Calculation"
    B  =B59/B60   <- as written in B61  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.45773109
    C  =C59/0.00344   <- as written in C61  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=7.492169524
[62] A="Cost effectiveness (in multiples of cash transfers), before leverage/funging" | D="Calculation"
    C  =sum(B45:C45)/sum(B56:C56)/B60   <- as written in C62  fmt #,##0.0
        values: C=6.943638729
[63] A="Cost effectiveness (in multiples of cash transfers), after accounting for leverage/funging, by group" | D="Calculation"
    B:C  =Leveragefunging!B119   <- as written in B63  fmt #,##0.0
        values: B=6.449467667, C=8.850429239
[64] A="Cost effectiveness (in multiples of cash transfers), after leverage/funging" | D="Calculation"
    C  =Leveragefunging!B121   <- as written in C64  fmt #,##0.0
        values: C=8.330774124
[65] A="% change in cost-effectiveness due to leverage/funging" | D="Calculation"
    C  =(C64-C62)/C62   <- as written in C65  fmt 0%
        values: C=0.199770675
[67] A="Cost per additional child vaccinated (for reference; not used in calculations)" | D="Calculation"
    B:C  =B56/B49   <- as written in B67  fmt "$"#,##0
        values: B=73.44341504, C=112.3479381
```
