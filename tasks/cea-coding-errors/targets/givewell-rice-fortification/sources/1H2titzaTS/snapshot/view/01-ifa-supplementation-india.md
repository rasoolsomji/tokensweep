# IFA supplementation India

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="NOTE: This CEA was modeled based on our CEA for Fortify Health's iron fortification program. We have not yet adjusted the cell descriptions and notes in column A to refer specifically to Evidence Action's IFA supplementation program. We have specifically highlighted inputs in red where we've made updates to our previous inputs to account for differences between Evidence Action's IFA supplementatio…"
[3] B="Evidence Action's IFA supplementation program India (10 year timeline)" | C="Notes"
[4] A="Anemia morbidity averted"
[5] A="Annual YLDs per person attributed to dietary iron deficiency in India" [note] | C="See "Counterfactual burden" tab. This input includes upward adjustments to account for: 1) higher burden among children not receiving supplementation (since we model the benefits of Evidence Action's program as coming from an increase in the number of children receiving supplementation who would not have received it otherwise), and 2) higher burden in the 5 Indian states where EvAc is working rela…"
    B  ='Counterfactual burden'!B49/100000   <- as written in B5  fmt 0.0000
        values: B=0.01366588024
[6] A="Relative risk of iron deficiency with iron fortification from academic literature" [note] | C="See results for the effect of iron supplementation on iron deficiency among children 5-12 years on Table 3 of the Low et al. 2013 meta-analysis (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3832580/)."
    B  entered values: B=0.21  fmt 0%
[7] A="Internal validity adjustment for iron deficiency" [note]
    B  entered values: B=0.9  fmt 0%
[8] A="External validity adjustment for iron deficiency" [note] | C="Adding 20% discount to account for weekly/biweekly vs daily supplementation and time children spend out of school/AWCs."
    B  =1-(0.1+0.1)   <- as written in B8  fmt 0%
        values: B=0.8
[9] A="Discount for partial supplementation" | C="We roughly assume that trials included in Low et al. 2013 (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3832580/) measure the effect of moving from no supplementation to full coverage (i.e. that treatment groups received full coverage and control groups received no coverage). The discount here accounts for our best guess that some of the increase in coverage from IFA will come from going from part…"
    B  entered values: B=0.85  fmt 0%
[10] A="Anemia YLDs per person 0-14 years averted by iron fortification" | C="Calc. We assume the effect size reported in Low et al. 2013 for children 5-12 years is equivalent to the effect size for children 0-14 years."
    B  =B5*(1-B6)*B7*B8*B9   <- as written in B10  fmt 0.0000
        values: B=0.00660717978
[11] A="Value assigned to 1 YLD averted" [note]
    B  entered values: B=2.3  fmt 0.0
[12] A="Units of value per beneficiary" | C="Calc"
    B  =B10*B11   <- as written in B12  fmt 0.0000
        values: B=0.01519651349
[14] A="Cognitive benefits in children"
[15] A="Percent of population that's 0-14 years old" [note] | C="Adjusted for program-specific age structure (6 months to 19 years)"
    B  ='Source Targeted children'!C17   <- as written in B15  fmt 0.0%
        values: B=0.8343802395
[16] A="Proportion of children 0-14 with dietary iron deficiency" [note] | C="See "Counterfactual burden" tab. This input includes upward adjustments to account for: 1) higher burden among children not receiving supplementation (since we model the benefits of Evidence Action's program as coming from an increase in the number of children receiving supplementation who would not have received it otherwise), and 2) higher burden in the 5 Indian states where EvAc is working rela…"
    B  ='Counterfactual burden'!B100   <- as written in B16  fmt 0.0%
        values: B=0.3470796844
[17] A="Increase in IQ from iron supplementation in children with anemia (standard deviations)" [note]
    B  entered values: B=0.3
[18] A="Internal validity adjustment for IQ in children" [note]
    B  entered values: B=0.7  fmt 0%
[19] A="External validity adjustment for IQ in children" [note] | C="Adding 40% discount to account for weekly/biweekly vs daily supplementation and time children spend out of school/AWCs, and children under 3 likely not benefitting from cognitive improvements."
    B  =70%-(0.1+0.1+'Source Targeted children'!C26)   <- as written in B19  fmt 0.0%
        values: B=0.2871792276
[20] A="IQ points per standard deviation" [note]
    B  entered values: B=15
[21] A="Increase in IQ from iron fortification in children with iron deficiency (points)" | C="Calc"
    B  =B17*B20*B18*B19*B9   <- as written in B21  fmt 0.00
        values: B=0.7689223819
[22] A="Percentage increase in wages/consumption for every 1 point increase in IQ" [note]
    B  entered values: B=0.0067  fmt 0.0%
[23] A="Adjustment to amortize benefits" [note]
    B  entered values: B=0.1  fmt 0.0%
[24] A="Percent of cognitive benefit that is retained into adulthood" [note]
    B  entered values: B=0.33  fmt 0%
[25] A="Multiplier for resource sharing" [note]
    B  entered values: B=2
[26] A="Percent increase in consumption from one year of iron fortification (cohort mean)" | C="Calc"
    B  =B21*B22*B23*B24*B25*B15*B16   <- as written in B26  fmt 0.000%
        values: B=9.846784762e-05
[27] A="Mean increase in annual ln(consumption)" | C="Calc"
    B  =LN(1+B26)-LN(1)   <- as written in B27  fmt 0.00000
        values: B=9.846299998e-05
[28] A="Mean number of years between supplementation and initial consumption benefits" [note]
    B  entered values: B=11
[29] A="Median duration of consumption benefits" [note]
    B  entered values: B=40
[30] A="Discount rate" [note]
    B  entered values: B=0.04  fmt 0%
[31] A="Present value of lifetime benefits" | C="Calc"
    B  =PV(B30,B28+B29,-B27)-PV(B30,B28,-B27)   <- as written in B31  fmt #,##0.0000
        values: B=0.001265939627
[32] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    B  entered values: B=1.44  fmt 0.00
[33] A="Units of value per beneficiary" | C="Calc"
    B  =B31*B32   <- as written in B33  fmt 0.00000
        values: B=0.001822953063
[35] A="Cognitive benefits in adults"
[36] A="Proportion of cohort of income-earning age" [note] | C="Adjusted for program-specific age structure (6 months to 19 years)"
    B  =1-B15   <- as written in B36  fmt 0%
        values: B=0.1656197605
[37] A="Proportion of working-age adults that have dietary iron deficiency" [note] | C="See "Counterfactual burden" tab. This input includes upward adjustments to account for: 1) higher burden among children not receiving supplementation (which we assume to be the primary IFA program beneficiaries), and 2) higher burden in the 5 Indian states where EvAc is working."
    B  ='Counterfactual burden'!B101   <- as written in B37  fmt 0.0%
        values: B=0.3032632042
[38] A="Increase in IQ from iron supplementation in adults with anemia (standard deviations)" [note]
    B  entered values: B=0.35
[39] A="Internal validity adjustment for IQ in adults" [note]
    B  entered values: B=0.85  fmt 0%
[40] A="External validity adjustment for IQ in adults" [note] | C="Adding 20% discount to account for weekly/biweekly vs daily supplementation and time children spend out of school/AWCs."
    B  =60%-(0.1+0.1)   <- as written in B40  fmt 0.0%
        values: B=0.4
[41] A="IQ points per standard deviation" [note]
    B  entered values: B=15
[42] A="Increase in IQ from iron fortification in average adult (points)" | C="Calc"
    B  =B36*B37*B38*B39*B40*B41*B9   <- as written in B42  fmt 0.00
        values: B=0.0762059739
[43] A="Percentage increase in wages/consumption for every 1 point increase in IQ" [note]
    B  entered values: B=0.0067  fmt 0.0%
[44] A="Multiplier for resource sharing" [note]
    B  entered values: B=2
[45] A="Percentage increase in consumption from iron fortification in average adult" | C="Calc"
    B  =B42*B43*B44   <- as written in B45  fmt 0.00%
        values: B=0.00102116005
[46] A="Increase in annual ln(consumption)" | C="Calc"
    B  =LN(1+B45)-LN(1)   <- as written in B46  fmt 0.0000
        values: B=0.001020639021
[47] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    B  entered values: B=1.44  fmt 0.00
[48] A="Units of value per beneficiary" | C="Calc"
    B  =B46*B47   <- as written in B48  fmt 0.000
        values: B=0.00146972019
[50] A="Intervention cost"
[51] A="Annual cost per person (nominal USD), with adjustment" | C="Calc"
    B  ='Cost and RFMF'!B4+'Cost and RFMF'!B5   <- as written in B51  fmt "$"#,##0.00
        values: B=0.8119439999
[53] A="Downside adjustments"
[54] A="Total downside adjustment factor" | C="This is a rough guess. It is intended to capture risk of wastage, quality of monitoring and evaluation, and confidence in funds being used for the intended purpose."
    B  entered values: B=-0.1  fmt 0%
[56] A="Inclusion/exclusion"
[57] A="Concern that the supplementation is less effective against severe anemia" | C="Based on our conversation with an expert in iron interventions, our understanding is that supplementation and fortification are relatively less effective against severe anemia. In India, we estimate roughly 20% of anemia burden is due to severe anemia (calculations are internal). Because we're unsure about how important this adjustment is, we apply a lower adjustment."
    B  entered values: B=-0.15  fmt 0%
[58] A="Effect being smaller when we model using anemia rather than iron deficiency" | C="We've also tried modeling supplementation programs as reduction in anemia (as opposed to iron deficiency). We find results are slightly lower using this approach so apply a small downward adjustment."
    B  entered values: B=-0.05  fmt 0%
[59] A="Benefits from folic acid" | C="In addition to iron, supplements also provide folic acid. We have not modeled additional benefits of folic acid but apply a small upward adjustment."
    B  entered values: B=0.1  fmt 0%
[60] A="Increased beneficiaries due to private school participation" | C="The target population only includes children in private schools; however, states might decide to scale the program to all private schools, depending on the result of the pilot (see associated grant page for more information). We’d guess this would increase the target population by ~30% (see "Source: Targeted children" tab). We guess this is fairly unlikely (<50% chance) so the positive adjustment …"
    B  entered values: B=0.1  fmt 0%
[61] A="Total adjustment for additional benefits and negative or offsetting impacts" | C="Calc"
    B  =sum(B57:B60)   <- as written in B61  fmt 0%
        values: B=0
[63] A="Results"
[64] A="Units of value per dollar donated, initial" | C="Calc"
    B  =(B12+B33+B48)/B51   <- as written in B64  fmt #,##0.00
        values: B=0.02277150487
[65] A="Cost-effectiveness, multiples of cash transfers from GiveDirectly, initial" [note] | C="Calc"
    B  =B64/0.00335   <- as written in B65  fmt #,##0.0
        values: B=6.79746414
[67] A="Units of value per dollar donated, after downside adjustments and inclusion/exclusion" | C="Calc"
    B  =B64*(1+B54)*(1+B61)   <- as written in B67  fmt #,##0.00
        values: B=0.02049435438
[68] A="Cost-effectiveness, multiples of cash transfers from GiveDirectly, after downside adjustments and inclusion/exclusion" [note] | C="Calc"
    B  =B67/0.00335   <- as written in B68  fmt #,##0.0
        values: B=6.117717726
[70] A="Cost-effectiveness, multiples of cash transfers from GiveDirectly, after accounting for leverage/funging" [note] | C="Calc. We add a leverage/funging adjustment since this IFA is a technical assistance intervention."
    B  ='Leverage and funging'!B65   <- as written in B70  fmt #,##0.0
        values: B=11.48630668
[72] A="Contribution of each outcome to overall cost-effectiveness"
[73] A="Percent of value coming from anemia morbidity averted" | C="Calc"
    B  =B12/(B12+B33+B48)   <- as written in B73  fmt 0%
        values: B=0.8219135704
[74] A="Percent of value coming from cognitive benefits in children" | C="Calc"
    B  =B33/(B12+B33+B48)   <- as written in B74  fmt 0%
        values: B=0.09859563259
[75] A="Percent of value coming from cognitive benefits in adults" | C="Calc"
    B  =B48/(B12+B33+B48)   <- as written in B75  fmt 0%
        values: B=0.07949079699
```
