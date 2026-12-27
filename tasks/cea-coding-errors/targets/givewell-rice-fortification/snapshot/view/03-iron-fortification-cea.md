# Iron fortification CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | C="type" | D="Overall" | E="West Bengal" | F="Madya Pradesh" | G="Source"
[2]
    E:F  =E144   <- as written in E2  fmt 0.0
        values: E=10.85196934, F=10.83129202
[3] A="Costs"
[4] A="GiveWell costs"
[5] B="Program cost" | C="input" | G="NI Budget"
    E  =('NI Cost'!B55-'NI Cost'!B45*1.15)*('NI Cost'!B42/sum('NI Cost'!B42:B43))   <- as written in E5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: E=2430969.421
    F  ='NI Cost'!E35-'NI Cost'!E25*1.15-E5   <- as written in F5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=1637163.679
[6] A="Cost breakdown"
[7] B="Percentage of total costs covered by the grantee" [note] | C="input" | G="GW assumption"
    E:F  entered values: E=1, F=1  fmt 0%
[8] A="Cost per person covered"
[9] B="Annual cost per person consuming iron-fortified rice (NaFeEDTA)" [note] | C="input"
    E:F  =E5/E12   <- as written in E9  fmt "$"#,##0.0000
        values: E=0.01425490534, F=0.01344017671
[10] A="Outputs"
[11] A="Number of individuals covered by iron fortification program"
[12] B="Number of people-years of support" | C="calc"
    E  ='Effect on iron intake'!B23*'Effect on iron intake'!B25   <- as written in E12  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=170535641
    F  ='Effect on iron intake'!B24*'Effect on iron intake'!B25   <- as written in F12  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=121811172.2
[13] A="Program impact on iron intake"
[14] B="Increase in coverage of rice fortified above minimum standard over the counterfactual thanks to Nutrition International support, average over 3 years" [note]
    D  ='Effect on iron intake'!B36*'Effect on iron intake'!B37*'Effect on iron intake'!B45   <- as written in D14  fmt 0%
        values: D=0.076
[15] B="Average iron content in rice fortified above minimum standard (mg/kg of rice)" [note]
    D  ='Effect on iron intake'!B32   <- as written in D15  fmt #,##0.00
        values: D=37.85714286
[16] B="Average iron content in rice fortified below minimum standard (mg/kg of rice)" [note]
    D  ='Effect on iron intake'!B33   <- as written in D16  fmt #,##0.00
        values: D=18.2
[17] B="Increase in iron (ferric pyrophosphate) in adequately fortified rice (mg/kg of rice) over the counterfactual thanks to Nutrition International support, average over 3 years"
    D  =(((D15*D14)-(D16*D14)))   <- as written in D17  fmt #,##0.00
        values: D=1.493942857
[18] B="Estimated fortified rice consumption, per person, per day (kg)"
    D  ='Effect on iron intake'!B22/1000   <- as written in D18  fmt #,##0.00
        values: D=0.1336
[19] B="Increase in iron intake (ferric pyrophosphate)per week (mg)"
    D  =$D$17*$D$18*7   <- as written in D19  fmt #,##0.00
        values: D=1.39713536
[20] B="Adjustment for difference in absorption between ferric pytophosphate and NaFeEDTA"
    D  ='Effect on iron intake'!J4   <- as written in D20  fmt #,##0.00
        values: D=0.2173913043
[21] B="Total additional iron intake per individual per week, NaFeEDTA-equivalent (mg)"
    E:F  =$D$19*$D$20   <- as written in E21  fmt #,##0.00
        values: E=0.3037250783, F=0.3037250783
[22] A="Outcomes"
[23] A="Anemia morbidity averted"
[24] B="Annual anemia years lived with disability (YLDs) per 100,000 people, all ages, GBD 2021, India" | C="supp" | G=""GBD 2021 estimates" sheet"
    E  =filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes", 'GBD 2021 estimates'!E4:E="All ages",'GBD 2021 estimates'!F4:F="India",'GBD 2021 estimates'!G4:G="YLDs",'GBD 2021 estimates'!H4:H="Rate (per 100,000)")   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=1272.0174
    F  =E24   <- as written in F24  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=1272.0174
[25] B="Adjustment for future anemia trends" [note]
    E:F  entered values: E=-0.2, F=-0.25  fmt 0%
[26] B="Adjustment for socioeconomic status of beneficiaries" | G="We set this to zero since our understanding is that the programs reach the majority of population in the states (88m of 91m in WB and 54 of 72m in MP, based on conversations with NI.)"
    E:F  entered values: E=0, F=0  fmt 0%
[27] B="Adjustment for state-level anemia burden" | G="Calc"
    E  ='GBD 2021 State-level Data'!I180/'GBD 2021 Anemia YLD Data'!P11-1   <- as written in E27  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.2349398786
    F  ='GBD 2021 State-level Data'!I135/'GBD 2021 Anemia YLD Data'!P11-1   <- as written in F27  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.1323434824
[28] B="Annual anemia years lived with disability (YLDs) per 100,000 people, all ages, GBD 2021, adjusted" | G="Calc"
    E:F  =E24*(1+E25)*(1+E26)*(1+E27)   <- as written in E28  fmt #,##0
        values: E=1256.692011, F=1080.270459
[29] B="Risk ratio for anemia, rice fortification with iron, GiveWell's meta-analysis" [note] | C="input" | G="https://www.google.com/url?q=https://docs.google.com/document/d/1InuhgERhIBF2izj-j8_HN3ClkGGi5uG9fT30rSO45YM/edit?usp%3Dsharing&sa=D&source=editors&ust=1728656840395808&usg=AOvVaw1p7SYm85YgkrRUMLnrDH9d"
    E:F  entered values: E=0.71, F=0.71
[30] B="Reduction in anemia prevalence from iron fortification" | C="calc"
    E:F  =1-E29   <- as written in E30  fmt 0%
        values: E=0.29, F=0.29
[31] A="External validity adjustments"
[32] B="Proportion of anemia YLDs attributed to dietary iron deficiency, all ages" | C="supp" | G=""GBD 2021 estimates" sheet"
    E  =filter('GBD 2021 estimates'!BC4:BC,'GBD 2021 estimates'!AV4:AV="Dietary iron deficiency",'GBD 2021 estimates'!AX4:AX="All ages",'GBD 2021 estimates'!AY4:AY="India",'GBD 2021 estimates'!BB4:BB=2021) /filter('GBD 2021 estimates'!BC4:BC,'GBD 2021 estimates'!AV4:AV="All causes",'GBD 2021 estimates'!AX4:AX="All ages",'GBD 2021 estimates'!AY4:AY="India",'GBD 2021 estimates'!BB4:BB=2021)   <- Google-only formula recovered from the export wrapper, as in E32; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.6922853712
    F  =E32   <- as written in F32  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.6922853712
[33] B="Proportion of anemia YLDs attributed to dietary iron deficiency, trials included in GiveWell's meta-analysis" | C="supp" | G=""GBD 2021 estimates" sheet"
    E:F  ='Iron fortification trials'!$M$13   <- as written in E33  fmt 0%
        values: E=0.6524914818, F=0.6524914818
[34] B="Adjustment for differences in proportion of anemia YLDs attributed to dietary iron deficiency" | C="calc"
    E:F  =E32/E33-1   <- as written in E34  fmt 0.0%
        values: E=0.06098759988, F=0.06098759988
[35] B="Assumed effect of inflammation on iron absorption" [note] | C="input" | G="GW estimate"
    E:F  entered values: E=0.2, F=0.2  fmt 0%
[36] B="Inflammation exposure index rating (as a % of max score) in program population" | C="input"
    E:F  ='NI EV'!$B$39   <- as written in E36  fmt 0%
        values: E=0.1453312185, F=0.1453312185
[37] B="Inflammation exposure index rating (as a % of max score) in study population" | C="supp"
    E:F  ='NI EV'!$B$40   <- as written in E37  fmt 0%
        values: E=0.1438068128, F=0.1438068128
[38] B="Adjustment for inflammation in program compared to study population" | C="calc"
    E:F  =((E37/E36-1)*E35)   <- as written in E38  fmt 0.0%
        values: E=-0.002097836435, F=-0.002097836435
[39] B="Adjustment for fortification implemented at scale" [note] | C="input" | G="GW estimate"
    E:F  entered values: E=-0.2, F=-0.2  fmt 0%
[40] B="Dose adjustment for program settings relative to trial settings" | C="input"
    E  =($E$21/'Effect on iron intake'!$L$15)-1   <- as written in E40  (pattern 1 of 2 in this row)  fmt 0%
        values: E=-0.9785975532
    F  =($F$21/'Effect on iron intake'!$L$15)-1   <- as written in F40  (pattern 2 of 2 in this row)  fmt 0%
        values: F=-0.9785975532
[41] B="Fortification duration adjustment (relative to trial settings)" [note]
    E:F  =1/0.4-1   <- as written in E41  fmt 0%
        values: E=1.5, F=1.5
[42] B="Assumed effect of increased iron intake on anemia prevalence" | C="input" | G="We intend to do future research on this parameter."
    E:F  entered values: E=1, F=1  fmt 0%
[43] B="Adjustment for cooking methods" [note]
    E:F  =average(average(0.8,1), average(0.55,1))-1   <- as written in E43  fmt 0%
        values: E=-0.1625, F=-0.1625
[44] B="Adjustment for tea and phytic acid consumption" [note]
    E:F  =('NI EV'!$B$35-1)*2   <- as written in E44  fmt 0%
        values: E=-0.2504875864, F=-0.2504875864
[45] A="Final adjustments"
[46] B="Internal validity adjustment" | C="input" | G="We use a -25% downwards adjustments for internal validity, to account for risk of bias. This is in line with Peña‐Rosas et al. 2019’s assessment, which flags the level of certainty as “low”, due to risk of bias (the baseline characteristics were not similar in all groups and the method of randomisation was unclear in half of the studies) and indirectness (studies used different cut‐off levels of h…"
    E:F  entered values: E=-0.25, F=-0.25  fmt 0%
[47] B="External validity adjustment" | C="calc"
    E:F  =(1+E34)*(1+E38)*(1+E39)*(1+(E40*E42))*(1+(E41*E42))*(1+E43)*(1+E44)-1   <- as written in E47  fmt 0%
        values: E=-0.9715517641, F=-0.9715517641
[48] A="Adjusted anemia morbidity averted"
[49] B="Adjusted reduction in anemia from iron fortification" | C="calc"
    E:F  =E30*(1+E46)*(1+E47)   <- as written in E49  fmt 0.0%
        values: E=0.006187491307, F=0.006187491307
[50] B="Annual anemia YLDs (all ages) averted by iron fortification" | C="calc"
    E:F  =E28*(E12/100000)*E49   <- as written in E50  fmt #,##0
        values: E=13260.46074, F=8142.058611
[51] B="Units of value assigned to 1 YLD averted" | C="input" | G="GW moral weights and discount rate"
    E:F  entered values: E=2.3, F=2.3
[52] B="Units of value from anemia YLDs averted" | C="calc"
    E:F  =E50*E51   <- as written in E52  fmt #,##0
        values: E=30499.0597, F=18726.7348
[53] A="Development benefits"
[54] A="Estimates from Niemesh 2015 on the introduction of iron fortification in the United States"
[55] B="Estimate of increase in income as an adult from exposure to iron fortification through ages 0 to 19 at a one standard deviation difference in baseline iron consumption, Niemesh 2015" [note] | C="input" | G="Niemesh 2015"
    E:F  entered values: E=0.019, F=0.019  fmt 0.0%
[56] B="Proportion of population consuming less than 75% of RDA of iron, United States, pre-fortification" [note] | C="input" | G="Niemesh 2015"
    E:F  entered values: E=0.4, F=0.4  fmt 0%
[57] B="Estimate of annual income increase among iron deficient population" [note] | C="calc" | G="Niemesh 2015"
    E:F  =E55/E56   <- as written in E57  fmt 0%
        values: E=0.0475, F=0.0475
[58] B="Number of years of exposure to iron fortification for estimate" [note] | C="input"
    E:F  entered values: E=15, F=15  fmt #,##0
[59] B="Estimate of income increase among iron deficient population, one year of fortification" | C="calc"
    E:F  =E57/E58   <- as written in E59  fmt 0.00%
        values: E=0.003166666667, F=0.003166666667
[60] A="Adjustments to Niemesh 2015 estimate for current program settings"
[61] B="Increase in iron consumption per day following fortification, Niemesh 2015 (mg)" [note] | C="input" | G="Niemesh 2015"
    E:F  =14-10.5   <- as written in E61  fmt #,##0.0
        values: E=3.5, F=3.5
[62] B="Absorption adjustment factor for electrolytic iron in wheat, relative to NaFeEDTA" | C="input"
    E  ='Bioavailability-adjusted iron a'!C5   <- as written in E62  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: E=0.3333333333
    F  ='Bioavailability-adjusted iron a'!C5   <- as written in F62  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: F=0.3333333333
[63] B="NaFeEDTA-equivalent increase in iron consumption per day (mg), Niemesh 2015" | C="calc"
    E:F  =E61*E62   <- as written in E63  fmt #,##0.0
        values: E=1.166666667, F=1.166666667
[64] B="NaFeEDTA-equivalent increase in iron consumption per day, current program" | C="input"
    E:F  =E21/7   <- as written in E64  fmt #,##0.00
        values: E=0.04338929689, F=0.04338929689
[65] B="Assumed effect of increased iron intake on anemia prevalence" | C="feed"
    E:F  =E42   <- as written in E65  fmt 0%
        values: E=1, F=1
[66] B="Adjustment for differences in iron increase between study and program settings" | C="calc"
    E:F  =(E64/E63-1)*E65   <- as written in E66  fmt 0%
        values: E=-0.9628091741, F=-0.9628091741
[67] B="Replicability adjustment" | C="input"
    E:F  entered values: E=-0.6, F=-0.6  fmt 0%
[68] B="Estimate of income increase per year of iron fortification among iron-deficient population, program settings" | C="calc"
    E:F  =E59*(1+E66)*(1+E67)   <- as written in E68  fmt 0.000%
        values: E=4.710837949e-05, F=4.710837949e-05
[69] B="Adjusted increase in ln(income) per anemia case averted among people under age 15" | C="calc"
    E:F  =ln(1+E68)-ln(1)   <- as written in E69  fmt #,##0.000
        values: E=4.710726992e-05, F=4.710726992e-05
[70] B="Average number of years between receiving iron and the beginning of long-term benefits" [note] | C="input"
    E:F  =17-average(0,14)   <- as written in E70  fmt #,##0
        values: E=10, F=10
[71] B="Discount rate for future benefits" | C="input" | G="GW's moral weights and discount rate"
    E:F  entered values: E=0.04, F=0.04  fmt 0%
[72] B="Discounted increase in ln(income) per person with dietary iron deficiency among people under age 15" | C="calc"
    E:F  =E69/(1+E71)^E70   <- as written in E72  fmt #,##0.000
        values: E=3.182398365e-05, F=3.182398365e-05
[73] B="Expected number of years the long-term benefits of iron interventions last" [note] | C="input"
    E:F  entered values: E=40, F=40  fmt #,##0
[74] B="Present value of individual lifetime benefits per person with dietary iron deficiency among people under age 15" | C="calc"
    E:F  =pv(E71,E73,-E72,,1)   <- as written in E74  fmt #,##0.000
        values: E=0.0006550803089, F=0.0006550803089
[75] B="Multiplier for resource sharing within households" [note] | C="input" | G="GW's analysis on estimating multiplier for benefits experienced by other household members"
    E:F  entered values: E=2, F=2  fmt #,##0
[76] A="Adjusted estimates of income increases in program settings"
[77] B="Present value of total lifetime benefits per person with dietary iron deficiency among people under age 15" | C="calc"
    E:F  =E74*E75   <- as written in E77  fmt #,##0.000
        values: E=0.001310160618, F=0.001310160618
[78] B="Proportion of children 0 to 14 with dietary iron deficiency, program settings" | C="supp" | G=""GBD 2021 estimates" sheet"
    E  =filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="Dietary iron deficiency",'GBD 2021 estimates'!E4:E="0 to 14",'GBD 2021 estimates'!F4:F="India",'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Rate (per 100,000)")/100000   <- Google-only formula recovered from the export wrapper, as in E78; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.34905005
    F  =E78   <- as written in F78  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.34905005
[79] B="Proportion of population that is 0 to 14 years old, program settings" | C="feed"
    E  =QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'Under 5'")/QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'All Ages'")+QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '5-14 years'")/QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'All Ages'")   <- Google-only formula recovered from the export wrapper, as in E79; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.2704749426
    F  =E79   <- as written in F79  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.2704749426
[80] B="Number of children 0 to 14 years old consuming iron-fortified wheat flour per year" | C="calc"
    E:F  =E12*E78*E79   <- as written in E80  fmt #,##0
        values: E=16100149.17, F=11500106.55
[81] B="Total present value of units of increase in units of annual ln(income) among people under age 15" | C="calc"
    E:F  =E77*E80   <- as written in E81  fmt #,##0
        values: E=21093.78139, F=15066.9867
[82] B="Value assigned to increasing ln(consumption) by one unit for one person for one year" | C="input" | G="GW's moral weights and discount rate"
    E:F  =1/ln(2)   <- as written in E82  fmt #,##0.0
        values: E=1.442695041, F=1.442695041
[83] B="Total units of value from development benefits in 0 to 14 year-olds" | C="calc"
    E:F  =E81*E82   <- as written in E83  fmt #,##0
        values: E=30431.8938, F=21737.067
[84] A="Neonatal deaths averted"
[85] B="Annual birth rate, per 1000" | C="input" | G="World Bank estimate"
    E:F  entered values: E=16, F=16
[86] B="Neonatal mortality rate (first 28 days)" [note] | C="input" | G="GBD 2021 Results Tool"
    E:F  =(27935.25/365*28)/100000   <- as written in E86  fmt 0.00%
        values: E=0.02142978082, F=0.02142978082
[87] B="Impact of iron supplementation on neonatal mortality, % reduction" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=0.26, F=0.26  fmt 0%
[88] B="Adjustment for proportion of reproductive-aged women with dietary iron deficiency, relative to trial settings" | C="supp" | G=""Neonatal mortality supplemental" sheet"
    E:F  ='Neonatal mortality supplemental'!$B$9*(1+E25)*E42/'Neonatal mortality supplemental'!$B$8-1   <- as written in E88  fmt 0%
        values: E=-0.0001956845487, F=-0.06268345426
[89] B="Percentage of women who take iron and folic acid supplements during pregnancy for at least 100 days" [note] | C="input" | G="NFHS-5 survey"
    E:F  entered values: E=0.44, F=0.44  fmt 0%
[90] B="Adjustment for self-report and social desirability bias" [note] | C="input" | G="Assumption."
    E:F  entered values: E=-0.25, F=-0.25  fmt 0%
[91] B="Percentage of women who take iron and folic acid supplements during pregnancy for at least 100 days, after adjustment" [note] | C="calc"
    E:F  =E89*(1+E90)   <- as written in E91  fmt 0%
        values: E=0.33, F=0.33
[92] B="Internal validity adjustment for use of post-hoc subgroup" | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=-0.3, F=-0.3  fmt 0%
[93] B="Internal validity adjustment for lack of clear causal mechanism" | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=-0.3, F=-0.3  fmt 0%
[94] B="External validity adjustment accounting for iron supplementation in the control group of Huda et al. 2022" | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=0.17, F=0.17  fmt 0%
[95] B="Overall internal validity adjustment for neonatal mortality" | C="calc"
    E:F  =(1+E92)*(1+E93)-1   <- as written in E95  fmt 0%
        values: E=-0.51, F=-0.51
[96] B="Overall external validity adjustment for neonatal mortality" | C="calc"
    E:F  =(1+E94)*(1+E88)-1   <- as written in E96  fmt 0%
        values: E=0.1697710491, F=0.09666035851
[97] B="% reduction after internal and external validity adjustments" | C="calc"
    E:F  =E87*(1-E91)*(1+E95)*(1+E96)   <- as written in E97  fmt 0%
        values: E=0.09984931721, F=0.09360873488
[98] B="Adjustment for lower effectiveness of iron fortification vs. supplementation" | C="calc"
    E:F  =E49/('Iron supplementation CEA'!$D$33/(1+'Iron supplementation CEA'!$D$29))   <- as written in E98  fmt 0.00%
        values: E=0.009053939242, F=0.009053939242
[99] B="% reduction in neonatal mortality, iron fortification" | C="calc"
    E:F  =E97*E98   <- as written in E99  fmt 0.0%
        values: E=0.0009040296513, F=0.0008475277981
[100] B="Deaths averted per 100,000 beneficiaries (general population)" | C="calc"
    E:F  =E85*E86*E99*100   <- as written in E100  fmt 0.0
        values: E=0.03099705166, F=0.02905973593
[101] B="Deaths averted per beneficiary-year" | C="calc"
    E:F  =E100/100000   <- as written in E101  fmt 0.00000000
        values: E=3.099705166e-07, F=2.905973593e-07
[102] B="Units of value from averting one neonatal death" | C="input" | G="GW's moral weights and discount rate"
    E:F  entered values: E=84, F=84
[103] B="Units of value per beneficiary" | C="calc"
    E:F  =E101*E102   <- as written in E103  fmt 0.000000
        values: E=2.603752339e-05, F=2.441017818e-05
[104] B="Units of value from averting neonatal deaths" | C="calc"
    E:F  =E103*E12   <- as written in E104  fmt #,##0
        values: E=4440.325743, F=2973.432417
[105] A="Increased physical work capacity"
[106] B="Increase in productivity from iron supplementation in people with anemia working manual labor jobs" [note] | C="supp" | G=""Work capacity supplemental calcs" sheet"
    E  ='Work capacity supplementary cal'!B11   <- as written in E106  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.07338383838
    F  =E106   <- as written in F106  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.07338383838
[107] B="Adjustment for lower effectiveness of iron fortification vs. supplementation" | C="feed"
    E:F  =E98   <- as written in E107  fmt 0.00%
        values: E=0.009053939242, F=0.009053939242
[108] B="Increase in productivity from iron fortification in people with anemia working manual labor jobs" | C="calc"
    E:F  =E106*E107   <- as written in E108  fmt 0.0%
        values: E=0.0006644128141, F=0.0006644128141
[109] B="Percentage of beneficiaries who are 15-64 years old (working age)" | C="supp" | G=""GBD 2021 estimates" sheet"
    E  =sum(QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '15-49 years'"),QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '50 to 54'"),QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '55 to 59'"),QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '60 to 64'"))/QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'All Ages'")   <- Google-only formula recovered from the export wrapper, as in E109; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.6625343689
    F  =E109   <- as written in F109  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.6625343689
[110] B="Percentage of beneficiaries 15-64 years old that have anemia" | C="supp" | G=""GBD 2021 estimates" sheet"
    E  =sum(filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes",'GBD 2021 estimates'!E4:E="15 to 49",'GBD 2021 estimates'!F4:F="India",'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Number"),filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes",'GBD 2021 estimates'!E4:E="50 to 54",'GBD 2021 estimates'!F4:F="India",'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Number"),filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes",'GBD 2021 estimates'!E4:E="55 to 59",'GBD 2021 estimates'!F4:F="India",'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Number"),filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes",'GBD 2021 estimates'!E4:E="60 to 64",'GBD 2021 estimates'!F4:F="India",'GBD 2021 estimates'!G4:G="Prevalence",'GBD 2021 estimates'!H4:H="Number")) / sum(filter('GBD 2021 …   <- Google-only formula recovered from the export wrapper, as in E110; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.4034776464
    F  =E110   <- as written in F110  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.4034776464
[111] B="Percentage of beneficiaries that are working age and have anemia" | C="calc"
    E:F  =E109*E110   <- as written in E111  fmt 0%
        values: E=0.2673178078, F=0.2673178078
[112] B="Percentage of beneficiaries that are working age and have anemia, adjusted for future trends"
    E:F  =E111*(1+E25)*E42   <- as written in E112  fmt 0%
        values: E=0.2138542463, F=0.2004883559
[113] B="Percentage of working-age beneficiaries who are employed and have physically demanding jobs" | C="supp" | G=""Work capacity supplemental calcs" sheet"
    E  ='Work capacity supplementary cal'!B35   <- as written in E113  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.325772
    F  =E113   <- as written in F113  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.325772
[114] B="Percentage of beneficiaries who have anemia, are working-age, are employed, and have physically demanding jobs" | C="calc"
    E:F  =E112*E113   <- as written in E114  fmt 0%
        values: E=0.06966772551, F=0.06531349267
[115] B="Degree to which increased productivity would flow through to higher income" [note] | C="input" | G="GW analysis of eyeglasses for rural Indian tea pickers RCT [unpublished]"
    E:F  entered values: E=0.3, F=0.3  fmt 0%
[116] B="Internal validity adjustment" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=-0.2, F=-0.2  fmt 0%
[117] B="External validity adjustment" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  =1.1*1.05-1   <- as written in E117  fmt 0%
        values: E=0.155, F=0.155
[118] B="Double counting adjustment" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=-0.5, F=-0.5  fmt 0%
[119] B="Average increase in income per beneficiary" | C="calc"
    E:F  =E108*E114*E115*(1+E116)*(1+E117)*(1+E118)   <- as written in E119  fmt 0.000%
        values: E=6.415534756e-06, F=6.014563834e-06
[120] B="Average increase in income per working-age beneficiary with anemia and physically demanding jobs" | C="calc"
    E:F  =E108*E115*(1+E116)*(1+E117)*(1+E118)   <- as written in E120  fmt 0.000%
        values: E=9.208761603e-05, F=9.208761603e-05
[121] B="Average increase in productivity per working-age beneficiary with anemia and physically demanding jobs" | C="calc"
    E:F  =E108*(1+E116)*(1+E117)*(1+E118)   <- as written in E121  fmt 0.000%
        values: E=0.0003069587201, F=0.0003069587201
[122] B="Average household size" [note] | C="input" | G="2019-21 India National Family Health Survey (NFHS-5)"
    E:F  entered values: E=4.4, F=4.4
[123] B="Proportion of household income coming from adults who consume iron-fortified foods" [note] | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=0.5, F=0.5  fmt 0%
[124] B="Multiplier for resource sharing" [note] | C="calc"
    E:F  =E122*E123   <- as written in E124
        values: E=2.2, F=2.2
[125] B="Increase in annual ln(consumption)" | C="calc"
    E:F  =ln(1+(E119*E124))-ln(1)   <- as written in E125  fmt 0.000
        values: E=1.411407686e-05, F=1.323195289e-05
[126] B="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note] | C="input" | G="GW's moral weights and discount rate"
    E:F  entered values: E=1.44, F=1.44
[127] B="Units of value per beneficiary per year" | C="calc"
    E:F  =E125*E126   <- as written in E127  fmt 0.000
        values: E=2.032427068e-05, F=1.905401217e-05
[128] B="Units of value from increased physical work capacity" | C="calc"
    E:F  =E127*E12   <- as written in E128  fmt #,##0
        values: E=3466.012529, F=2320.991557
[129] A="Additional adjustments"
[130] A="Supplemental intervention-level adjustments"
[131] B="Risk of wastage and ineffective fortification" | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=-0.1, F=-0.1  fmt 0%
[132] B="Cognitive benefits in adults" | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=0.1, F=0.1  fmt 0%
[133] B="Benefits of other micronutrients" | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=0.05, F=0.05  fmt 0%
[134] B="Medical costs averted" | C="input" | G="GW iron supplementation and fortification intervention report"
    E:F  entered values: E=0.05, F=0.05  fmt 0%
[135] A="Summary of outcomes and cost-effectiveness estimates"
[136] B="Total units of value" | C="calc"
    E:F  =sum(E52,E83,E104,E128)*(1+sum(E131:E134))   <- as written in E136  fmt #,##0
        values: E=75721.02094, F=50334.04836
[137] B="Units of value per dollar" | C="calc"
    E:F  =E136/E5   <- as written in E137  fmt #,##0.00
        values: E=0.03114848763, F=0.03074466469
[138] B="Units of value per dollar, GiveDirectly" | C="input" | G="2023 GiveWell cost-effectiveness analysis – version 4 (public)"
    E:F  entered values: E=0.0033545, F=0.0033545  fmt 0.00000
[139] B="Cost-effectiveness, multiples of cash transfers, before supplemental adjustments" | C="calc"
    E:F  =E137/E138   <- as written in E139  fmt 0.0
        values: E=9.285582839, F=9.165200384
[140] B="Adjustment for behavioural activities" [note] | G="Rough guess."
    E:F  entered values: E=0.15, F=0.15  fmt 0%
[141] B="Adjustment for long term benefits" [note] | G="Rough guess."
    E:F  entered values: E=0.15, F=0.15  fmt 0%
[142] B="Adjustment for funging" [note]
    E  entered values: E=-0.05  fmt 0%
    F  =(('NI Cost'!$B$102/(($E$5+$F$5)/2/3))*0.25)*-1   <- as written in F142  fmt 0%
        values: F=-0.03840828118
[143] B="Adjustment for leverage"
    E:F  =(E5/2*0.005)/(E136*(1+E140))*-1   <- as written in E143  fmt 0%
        values: E=-0.0697919292, F=-0.07070862751
[144] B="Cost-effectiveness, multiples of cash transfers, after adjustments"
    E:F  =E139*(1+E140)*(1+E141)*(1+E142)*(1+E143)   <- as written in E144  fmt 0.0
        values: E=10.85196934, F=10.83129202
[146] A="Proportion of units of value from each benefit"
[147] B="Proportion of total benefits from anemia reduction" | C="calc"
    E:F  =E52/sum(E52,E83,E104,E128)   <- as written in E147  fmt 0%
        values: E=0.4430601337, F=0.4092539535
[148] B="Proportion of total benefits from development effects" | C="calc"
    E:F  =E83/sum(E52,E83,E104,E128)   <- as written in E148  fmt 0%
        values: E=0.4420844141, F=0.4750417358
[149] B="Proportion of total benefits from averted neonatal mortality" | C="calc"
    E:F  =E104/sum(E52,E83,E104,E128)   <- as written in E149  fmt 0%
        values: E=0.0645046548, F=0.06498137475
[150] B="Proportion of total benefits from increased physical work capacity and income" | C="calc"
    E:F  =E128/sum(E52,E83,E104,E128)   <- as written in E150  fmt 0%
        values: E=0.05035079737, F=0.05072293598
```
