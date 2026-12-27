# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="PATH"
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | O="Source" | P="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xcash" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=10.0437047, J=9.981619047, K=10.04361381, L=10.02276912, M=10.01910219
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | F="$" | G="input" | I:M="-" | O="PATH Grant Request"
    H  entered values: H=18200000  fmt "$"#,##0
[9] E="Rough share of total grant allocated to each country" [note] | F="$" | G="input" | H="-" | O="PATH, approach to staged malaria vaccine introduction acceleration support (unpublished)"
    I:M  entered values: I=0.15, J=0.25, K=0.15, L=0.3, M=0.15  fmt 0%
[11] C="Factors influencing cost per child"
[12] E="Percentage of children that receive four doses (relative to those who receive only three)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="GW supplemental calculations"
    H  entered values: H=0.6  fmt 0%
[13] E="Cost per child vaccinated, domestic governments (excluding vaccine costs)" | F="$" | G="input" | I:M="-" | O="GW analysis" | P="GW supplemental calculations"
    H  =AVERAGE(7.5,9)   <- as written in H13  fmt "$"#,##0.00
        values: H=8.25
[14] E="Cost per dose paid by countries with Gavi accelerated transition status" | F="%" | G="input" | H="-" | O="GW analysis" | P="GW supplemental analysis"
    I:M  entered values: I=0, J=0, K=0, L=0.35, M=0  fmt 0%
[15] E="Cost per dose paid by countries with Gavi initial self-financing status" | F="$" | G="input" | H="-" | O="GW analysis" | P="GW supplemental analysis"
    I:K  =MIN(0.2,H16)   <- as written in I15  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: I=0.2, J=0.2, K=0.2
    L  entered values: L=0  fmt "$"#,##0.00
    M  =MIN(0.2,H16)   <- as written in M15  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: M=0.2
[16] E="Cost per dose of vaccine" | F="$" | G="input" | H="-" | O="Nature article"
    I:M  entered values: I=9.81, J=3.9, K=3.9, L=3.9, M=3.9  fmt "$"#,##0.00
[17] E="Annual increase in coverage rates if a grant is made" | F="ppt" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0.05  fmt 0%
[18] E="Annual increase in coverage rates if a grant is not made" | F="ppt" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0.02  fmt 0%
[19] E="Numbers of years of protection provided by full vaccination schedule" | F="#" | G="input" | I:M="-" | O="GW analysis" | P="RTS,S Clinical Partnership 2015" [note]
    H  entered values: H=4
[21] A="Malaria population data"
[23] C="Malaria mortality rate among the vaccine-eligible population"
[24] E="Annual malaria mortality rate among people under age 5" | F="per 100k" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$AD$4:$AD$54,'GBD estimates'!$X$4:$X$54=I$2)   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  fmt 0
        values: I=405.3286161, J=323.4018915, K=175.4866986, L=285.2966994, M=245.2239618
[26] C="Malaria mortalities among the vaccine-eligible population"
[27] E="Malaria mortalities per year among people under 1 month" | F="#" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$S$4:$S$258,'GBD estimates'!$M$4:$M$258=I$2,'GBD estimates'!$O$4:$O$258="7-27 days")   <- Google-only formula recovered from the export wrapper, as in I27; the stored result is all the export keeps  fmt #,##0
        values: I=683.0121005, J=3092.749079, K=356.2081539, L=4224.06604, M=1000.24333
[28] E="Malaria mortalities per year among people aged 1-12 months" | F="#" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$S$4:$S$258,'GBD estimates'!$M$4:$M$258=I$2,'GBD estimates'!$O$4:$O$258="28-364 days")   <- Google-only formula recovered from the export wrapper, as in I28; the stored result is all the export keeps  fmt #,##0
        values: I=5135.61437, J=17514.10972, K=4677.58005, L=22863.38504, M=7448.549928
[29] E="Malaria mortalities per year among people aged 1-4" | F="#" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$S$4:$S$258,'GBD estimates'!$M$4:$M$258=I$2,'GBD estimates'!$O$4:$O$258="<5 years")-SUM(I27:I28)   <- Google-only formula recovered from the export wrapper, as in I29; the stored result is all the export keeps  fmt #,##0
        values: I=10576.74302, J=23471.0893, K=3924.87123, L=68548.67523, M=8936.972122
[30] E="Total malaria mortalities per year" | F="#" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$S$4:$S$258,'GBD estimates'!$M$4:$M$258=I$2,'GBD estimates'!$O$4:$O$258="All ages")   <- Google-only formula recovered from the export wrapper, as in I30; the stored result is all the export keeps  fmt #,##0
        values: I=26304.7468, J=57160.15456, K=20527.64862, L=191106.0925, M=22586.59252
[32] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)" [note]
[33] E="Proportion of children targeted for vaccination who are already covered by SMC" | F="%" | G="input" | H="-" | O="GW guesstimate" | P="Informed by Malaria Consortium's seasonal malaria chemoprevention programme: 2023 philanthropy report"
    I:M  entered values: I=0.95, J=0, K=0.2, L=0.6, M=0.05  fmt 0%
[34] E="Malaria-attributable deaths averted by SMC per year among children under age 5 living in areas where SMC is implemented" | F="per 1k" | G="input" | H="-" | O="GW Analysis" | P="GW Cross-Cutting parameters (internal)" | R="GW analysis & Malaria Consortium"
    I:K  entered values: I=2.7, J=1.1, K=1.3  fmt 0.0
    L:M  entered values: L=1.6, M=1.4  fmt #,##0.0
[36] C="Malaria incidence among people under age 15"
[37] E="Malaria incidence among people age 1 to 4" | F="per 100k" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$AO$4:$AO$105,'GBD estimates'!$AI$4:$AI$105=I$2,'GBD estimates'!$AK$4:$AK$105="1-4 years")   <- Google-only formula recovered from the export wrapper, as in I37; the stored result is all the export keeps  fmt #,##0
        values: I=60060.98378, J=94642.58735, K=83471.63637, L=75399.17222, M=70718.77021
[38] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$AO$4:$AO$105,'GBD estimates'!$AI$4:$AI$105=I$2,'GBD estimates'!$AK$4:$AK$105="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I38; the stored result is all the export keeps  fmt #,##0
        values: I=24693.60871, J=35845.96564, K=32584.04475, L=30218.50354, M=27394.99883
[40] A="Outcomes"
[42] C="Mortality reduction among people under age 5"
[43] E="Reduction in malaria incidence for children under age 5 who receive four doses of the vaccine (ITT effect)" | F="%" | G="input" | I:M="-" | O="GW Analysis" | P="RTS,S Clinical Partnership 2015" [note]
    H  entered values: H=0.363  fmt 0%
[44] E="Reduction in malaria incidence for children under age 5 who receive three doses of the vaccine (ITT effect)" | F="%" | G="input" | O="GW Analysis" | P="RTS,S Clinical Partnership 2015" [note]
    H  entered values: H=0.283  fmt 0%
[45] E="Internal validity adjustment" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[46] E="External validity adjustment" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[47] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=1  fmt 0%
[48] E="Indirect malaria deaths per direct malaria death" [note] | F="#" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0.75  fmt 0.00
[50] C="Mortality reduction among people over age 5" [note]
[51] E="Reduction in malaria incidence among the SMC-eligible population found in Cisse et al. 2016" [note] | F="%" | G="input" | I:M="-" | O="Cisse et al. 2016"
    H  entered values: H=0.6  fmt 0%
[52] E="Reduction in malaria incidence among the population too old to be eligible for SMC found in Cisse et al. 2016" [note] | F="%" | G="input" | I:M="-" | O="Cisse et al. 2016"
    H  entered values: H=0.26  fmt 0%
[53] E="Adjustment for differences in program coverage and transmission intensity in the populations studied by the Cisse et al. 2016 trial and the populations targeted by grantee programs" [note] | F="%" | G="input" | I:M="-" | O="GW analysis" | P="GW's analysis of the indirect effects of Malaria Consortium's SMC programs relative to Cisse et al. 2016"
    H  entered values: H=-0.6912579  fmt 0%
[55] C="Malaria prevalence reduction among people under age 15"
[56] E="National population age 1 to 4" | F="#" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="1 to 4")   <- Google-only formula recovered from the export wrapper, as in I56; the stored result is all the export keeps  fmt #,##0
        values: I=3159819.734, J=10821148.61, K=4037237.425, L=26401071.4, M=5581405.246
[57] E="National population age 5 to 14" | F="#" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I57; the stored result is all the export keeps  fmt #,##0
        values: I=6348445.622, J=24065680.16, K=8658112.544, L=60226436.53, M=11987722.12
[59] C="Long-term income increases for people under age 15"
[60] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's analysis of malaria income effect size"
    H  entered values: H=0.00645  fmt 0.0%
[61] E="Average number of years between getting vaccinated and the beginning of long-term benefits" [note] | F="#" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=12  fmt 0.0
[62] E="Discount rate for future benefits" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[63] E="Expected number of years the long-term benefits of gettiong vaccinated will last" [note] | F="#" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=40  fmt 0
[64] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:M="-" | O="GW analysis" | P="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2  fmt #,##0
[66] A="Value of outcomes"
[68] C="Value of outcomes"
[69] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:M="-" | O="GW value judgment" | P="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[70] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | F="UoV" | G="input" | I:M="-" | O="GW value judgment" | P="GW's moral weights and discount rate"
    H  entered values: H=73.1914  fmt 0
[71] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:M="-" | O="GW value judgment" | P="GW's moral weights and discount rate"
    H  =1/ln(2)   <- as written in H71  fmt 0.0
        values: H=1.442695041
[73] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[75] C="Cost-effectiveness of GiveDirectly"
[76] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | F="UoV" | G="input" | I:M="-" | O="GW analysis" | P="GW's GiveDirectly CEA"
    H  entered values: H=0.0033545  fmt 0.000
[78] A="Adjustments"
[80] C="Supplemental charity-level adjustments" [note]
[81] D="Risk of wastage"
[82] E="Double treatment" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[83] E="Ineffective goods" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[84] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[85] D="Quality of monitoring and evaluation"
[86] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[87] E="False monitoring results" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[88] D="Confidence in funds being used for intended purpose"
[89] E="Change of priorities" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=-0.02  fmt 0%
[90] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[91] E="Within-org fungibility" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=-0.05  fmt 0%
[93] C="Supplemental intervention-level adjustments" [note]
[94] E="Malaria morbidity" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[95] E="Short-term anemia effects" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[96] E="Investment of income increases" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[97] E="Treatment costs averted from prevention" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[98] E="Serious adverse events due to side effects of treatment" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.006  fmt 0%
[99] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.04  fmt 0%
[100] E="Subnational adjustments" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.032  fmt 0%
[101] E="Marginal funding goes to lower priority areas" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[103] A="Leverage and funging adjustment"
[105] C="Probability of scenarios in the absence of philanthropic funding"
[106] E="Scenario 1: Domestic governments would replace the grantee's costs" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[107] E="Scenario 2: Other actor(s) would replace the grantee's costs" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0.3  fmt 0%
[108] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[110] C="Counterfactual value of spending from non-philanthropic actors"
[111] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input" | I:M="-" | O="GW analysis" | P="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.0051  fmt 0.000
[112] E="Counterfactual value per dollar spent by the Global Fund or PMI" | F="UoV" | G="input" | I:M="-" | O="GW analysis" | P="GW's analysis of the counterfactual value of Global Fund spending"
    H  entered values: H=0.015433  fmt 0.000
[113] E="Counterfactual value per dollar spent by Gavi" | F="UoV" | G="input" | I:M="-" | O="GW analysis" | P="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.007
```
