# Template

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] C="Improving Access to Palliative Care in LMICs- Cost-effectiveness Estimate"
[3] C="Country: Zimbabwe"
[4] C="Impact" | D="Best case" | E="Geom. mean" | F="Worst case" | G="Zimbabwe" | H="Type of input" | I="Level of certainty" | J="Citation(s) for input and notes" | K="Comments/Uncertainties"
[5] C="Disease burden"
[6] C="Millions of days per 1000 population (rate)" | H="Citation" | I="high" | J="International Association for Hospice and Palliative Care (IAHPC) Global Data Platform to Calculate SHS and Palliative Care Need (2015)" | K="Upper bound: maximum rate in 2015. Lower bound: minimum rate in 2015. Uncertainty: values are likely to change in the past 8 years; however, given that this is a rate, the difference is expected to be marginal."
    D  =G6   <- as written in D6  (pattern 1 of 2 in this row)
        values: D=12.22
    E  =SQRT(D6*F6)   <- as written in E6  (pattern 2 of 2 in this row)
        values: E=6.671224775
    F:G  entered values: F=3.642, G=12.22
[7] C="Millions of days of SHS (total)" | H="Citation" | I="medium" | J="International Association for Hospice and Palliative Care (IAHPC) Global Data Platform to Calculate SHS and Palliative Care Need (2015)" | K="Upper bound: maximum rate in 2015. Lower bound: minimum rate in 2015. Uncertainty: values are likely to change in the past 8 years. Given that this is a total, the difference is expected to slightly influence results."
    D,F  entered values: D=191, F=57  fmt #,##0
    E  =SQRT(D7*F7)   <- as written in E7  (pattern 1 of 2 in this row)
        values: E=104.3407878
    G  =D7   <- as written in G7  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=191
[8] C="Count of people with SHS" | H="Citation" | I="medium" | J="1. International Association for Hospice and Palliative Care (IAHPC) Global Data Platform to Calculate SHS and Palliative Care Need (2015) 2. https://data.worldbank.org/indicator/SP.POP.GROW?end=2022&locations=ZW&start=2015" | K="SHS count was reported in 2015 (1). World Bank reports an estimated 2% annual population growth rate from 2015 to 2022 (2). Upper bound may assume that SHS increased proportional to population growth over the past 8 years. 591,000 + 591,000*0.02 %/year * 8 years = 685,560. Lower bound may assume that the count of SHS stayed the same or declined over 8 years. 4,430 of SHS counts are attributed to m…"
    D  =591000+591000*0.02*8   <- as written in D8  (pattern 1 of 4 in this row)  fmt #,##0
        values: D=685560
    E  =GEOMEAN(D8,F8)   <- as written in E8  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=634136.3648
    F  =591000-4430   <- as written in F8  (pattern 3 of 4 in this row)  fmt #,##0
        values: F=586570
    G  =E8   <- as written in G8  (pattern 4 of 4 in this row)  fmt #,##0
        values: G=634136.3648
[9] C="SHS days per person" | H="Calculation" | I="high" | K="It's math"
    D:F  =D7/D8*1000000   <- as written in D9  fmt #,##0
        values: D=278.6043526, E=164.5399848, F=97.17510272
[10] C="OR: No. of people in need of palliative care" | J="Khumalo T, Maasdorp V. The Island Hospice model of palliative care. Ecancermedicalscience. 2016 Jul 7;10:654. doi: 10.3332/ecancer.2016.654. PMID: 27563349; PMCID: PMC4970623." | K="what measure do you think makes more sense?"
    E  =SQRT(D10*F10)   <- as written in E10
        values: E=0
[12] C="Reduction of SHS through Intervention"
[15] C="Number of existing facilities providing palliative care" | H="Citation" | I="high" | J="Clark D, Wright M, Hunt J, Lynch T. Hospice and palliative care develop- mentinAfrica:amulti-methodreviewofservicesandexperiences.Journal of Pain and Symptom Management. 2007; 33(6):698-710." | K="There are two ways to represent this number: 1. Number of parent organizations with PC services or, 2. Number of total branches and satellites of parent organizations with PC services. According to APCA, Zimbabwe has 11 hospices/PC services but 25 PC services if including satellite operations separately. I am using the latter figure as it may be more representative of palliative care availability.…"
    D,F  entered values: D=26, F=25
    E  =ROUND(SQRT(D15*F15),0)   <- as written in E15
        values: E=25
[16] C="% of people with SHS having access to guideline-aligned palliative care / trained staff" | H="Estimated Input" | I="low" | K="We can estimate an upper bound of 0.5, assuming that current organizations are covering 50% of the need already, or that a new intervention is only able to support 50% of the need during its first few years of operation. No evidence was found in a brief search on an estimated coverage of PC need by current actors. A lower bound may consider that not all people in need are reached (a ballpark estim…"
    D,F  entered values: D=0.5, F=0.05  fmt 0%
    E  =SQRT(D16*F16)   <- as written in E16  fmt 0%
        values: E=0.158113883
[17] C="Number of people with SHS having access to palliative care / trained staff" | H="Calculation" | I="high"
    D:F  =D8*D16   <- as written in D17  fmt #,##0
        values: D=342780, E=100265.763, F=29328.5
[18] C="% of people with SHS in need of pain medication having access to pain medication or appropriate modes of relief (spiritual, financial aid etc)" | H="Estimated Input" | I="low" | K="A naive upper bound may assume that those that have access to guideline-aligned palliative care also have access to medications (it is legal to prescribe opioids for PC in Zimbabwe so we do not need to consider legal barriers around that) at 80% of the need being covered. A lower bound may represent barriers to accessing medications due to transport and stock shortages, or in prescribing medicatio…"
    D  entered values: D=0.9  fmt 0%
    E  =SQRT(D18*F18)   <- as written in E18  (pattern 1 of 3 in this row)  fmt 0%
        values: E=0.8049844719
    F  =D18-D18*0.2   <- as written in F18  (pattern 2 of 3 in this row)  fmt 0%
        values: F=0.72
    G  =E18   <- as written in G18  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.8049844719
[19] C="% of SHS cases detected by healthcare workers" | H="Estimated Input" | I="low" | K="A naive upper bound may assume that 90% of SHS need with access to guideline-aligned PC are seen. A lower bound may assume that only 50% of SHS need with access to guideline-aligned PC are seen."
    D,F  entered values: D=0.8, F=0.5  fmt 0%
    E  =SQRT(D19*F19)   <- as written in E19  fmt 0%
        values: E=0.632455532
[20] C="Proportion of people affected experiencing sufficient relief in SHS" | H="Calculation" | I="low" | K="D. in target pop set spaces table = % of SHS cases detected by healthcare workers x % of people with SHS in need of pain medication having access to pain medication x % of people with SHS having access to guideline-aligned palliative care/ trained staff"
    D:F  =D19*D18*D16   <- as written in D20  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.36, E=0.08049844719, F=0.018
    G  =E20   <- as written in G20  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.08049844719
[21] C="SHS days reduced = people with SHS impacted by intervention x days of suffering per person reduced" | H="Calculation" | I="low" | K="Count of people with SHS x % of people affected experiencing sufficient relief in SHS x conversion of SHS to WELLBYs. Naive conversion (not based on anything really, just ran out of time here): reduction in suffering by 10% increases WELLBY by 1 point. This is assuming that SHS is measured on a 1-10 point scale so reduction by 1 point = reduction of suffering by 10%, relatively speaking. Upper bou…"
    D:F  =D20*D8*D9   <- as written in D21  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=68760000, E=8399271.397, F=1026000
    G  =G8*G20   <- as written in G21  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=51046.99268
[23] C="Estimated post intervention State"
[24] C="Benefit from training health workers to deliver palliative care"
[25] C="Number of health workers enrolled in a course" | H="Value input" | I="low" | K="I made this up"
    D:F  =D79   <- as written in D25  fmt #,##0
        values: D=100, E=44.72135955, F=20
[26] C="Number of courses offered in a year" | H="Value input" | I="low" | K="I made this up. Once a quarter sounds manageable for a small nonprofit"
    D:F  =D80   <- as written in D26  fmt #,##0
        values: D=4, E=4, F=4
[27] C="Total number of health workers trained to deliver PC in a year" | H="Calculation" | I="high"
    D:F  =D25*D26   <- as written in D27
        values: D=400, E=178.8854382, F=80
[28] C="Years of operation for the organisation" | H="Value input" | K="You can change this number as you see fit"
    D:F  =D111   <- as written in D28  fmt #,##0
        values: D=5, E=5, F=5
    G  entered values: G=5  fmt #,##0
[29] C="Total number of health workers trained to deliver PC over lifetime" | H="Calculation" | I="high"
    D:F  =D28*D27   <- as written in D29  fmt #,##0
        values: D=2000, E=894.427191, F=400
[30] C="Patient caseload per health worker" | H="Citation" | I="medium" | J="Staffing a Specialist Palliative Care Service, a Team-Based Approach: Expert Consensus White Paper" | K="300 patients require (3 PC physicians + 12 RNs + 2 PC social workers) x 130% to account for nonclinical responsibilities taking up 30% of dedicated time = 22 total FTEs for 300 patients --> 13.6 patients per FTE These figures are for Canada. In Zimbabwe, due to staff shortages, there will realistically be higher patient caseloads per FTE, which is bad for health workers but good for cost-effective…"
    D:F  entered values: D=20, E=16, F=13  fmt #,##0
[31] C="Total patients cared for by health workers in year 1" | H="Calculation" | I="medium" | K="Calculation logic: every additional year, as more health workers are trained to deliver PC, the total number of patients that can be cared for also increases, linearly with year"
    D:F  =D30*D81   <- as written in D31  fmt #,##0
        values: D=8000, E=2862.167011, F=1040
[32] C="... in year 2" | H="Calculation" | I="medium"
    D:F  =D31+D31   <- as written in D32  fmt #,##0
        values: D=16000, E=5724.334022, F=2080
[33] C="... in year 3" | H="Calculation" | I="medium"
    D:F  =D32+D$31   <- as written in D33  fmt #,##0
        values: D=24000, E=8586.501034, F=3120
[34] C="... in year 4" | H="Calculation" | I="medium"
    D:F  =D33+D$31   <- as written in D34  fmt #,##0
        values: D=32000, E=11448.66804, F=4160
[35] C="... in year 5" | H="Calculation" | I="medium"
    D:F  =D34+D$31   <- as written in D35  fmt #,##0
        values: D=40000, E=14310.83506, F=5200
[36] C="Total patient-years cared for by health workers over lifetime" | H="Calculation" | I="medium"
    D:F  =sum(D31:D35)   <- as written in D36  fmt #,##0
        values: D=120000, E=42932.50517, F=15600
[37] C="SHS days per person per year" | H="Calculation" | I="high"
    D:F  =D9   <- as written in D37  fmt #,##0
        values: D=278.6043526, E=164.5399848, F=97.17510272
[38] C="Total SHS days given palliative care by health workers" | H="Calculation" | I="high"
    D:F  =D37*D36   <- as written in D38  fmt #,##0
        values: D=33432522.32, E=7064113.746, F=1515931.602
[40] C="Benefit from providing pain medication and palliative care products"
[41] C="Number of patients receiving pain meds and PC products in a year" | H="Calculation" | I="high"
    D:F  =D94   <- as written in D41  fmt #,##0
        values: D=137302.8126, E=14192.70921, F=1650.455041
[42] C="Years of operation for the organisation" | H="Value input" | K="You can change this number as you see fit"
    D:F  =D111   <- as written in D42  fmt #,##0
        values: D=5, E=5, F=5
    G  entered values: G=5  fmt #,##0
[43] C="Total patient-years receiving pain meds and PC products in a year" | H="Calculation" | I="high"
    D:F  =D42*D41   <- as written in D43  fmt #,##0
        values: D=686514.0628, E=70963.54607, F=8252.275207
[44] C="SHS days per person per year" | H="Calculation" | I="high"
    D:F  =D37   <- as written in D44  fmt #,##0
        values: D=278.6043526, E=164.5399848, F=97.17510272
[45] C="Total SHS days given palliative care by health workers" | H="Calculation" | I="high"
    D:F  =D44*D43   <- as written in D45  fmt #,##0
        values: D=191265806.1, E=11676340.79, F=801915.6909
[47] C="Total SHS days covered by both palliative care and pain meds & PC products" | H="Calculation" | I="high" | K="Logic: a patient needs to be covered by both palliative care and pain meds & PC products to get the full treatment. So the benefit will be capped by the lower of the two values"
    D:F  =MIN(D45,D38)   <- as written in D47  fmt #,##0
        values: D=33432522.32, E=7064113.746, F=801915.6909
[48] C="Proportion of people affected experiencing sufficient relief in SHS" | H="Calculation" | I="low" | K="D. in target pop set spaces table = % of SHS cases detected by healthcare workers x % of people with SHS in need of pain medication having access to pain medication x % of people with SHS having access to guideline-aligned palliative care/ trained staff"
    D:F  =D20   <- as written in D48  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.36, E=0.08049844719, F=0.018
    G  =E48   <- as written in G48  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.08049844719
[49] C="Total SHS days reduced via pain medication" | H="Calculation"
    D:F  =D47*D48   <- as written in D49  fmt #,##0
        values: D=12035708.03, E=568650.1873, F=14434.48244
[51] C="Intervention effectiveness - direct benefit to patients" | H="Value input" | I="high"
    D:F  =D49   <- as written in D51  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=12035708.03, E=568650.1873, F=14434.48244
    G  =G21-#REF!   <- as written in G51  (pattern 2 of 2 in this row)
        values: G=#REF!
[53] C="Certainty discount - for weaker evidence" | H="totally made up"
    D,F  entered values: D=1, F=0.5  fmt 0.0%
    E  =SQRT(D53*F53)   <- as written in E53  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7071067812
    G  =E53   <- as written in G53  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.7071067812
[54] C="Generalisability discount - country of intervention similar to country in RCT" | H="totally made up"
    D,F  entered values: D=1, F=0.7  fmt 0.0%
    E  =SQRT(D54*F54)   <- as written in E54  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.8366600265
    G  =E54   <- as written in G54  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.8366600265
[55] C="Bias discount - effect size is from potentially biased source" | H="totally made up"
    D,F  entered values: D=1, F=0.5  fmt 0.0%
    E  =SQRT(D55*F55)   <- as written in E55  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7071067812
    G  =E55   <- as written in G55  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.7071067812
[56] C="Total discount"
    D:F  =PRODUCT(D53:D55)   <- as written in D56  fmt 0.00%
        values: D=1, E=0.4183300133, F=0.175
[57] C="Intervention effectiveness - corrected by discount"
    D:G  =D51*D53*D54*D55   <- as written in D57  fmt #,##0
        values: D=12035708.03, E=237883.4404, F=2526.034426, G=#REF!
[59] C="Indirect effects and externalities"
[60] C="Positive indirect effects"
[61] C="Household spillover %" | H="Citation" | I="low" | J="HLI pain relief report" | K="53% seems optimistic, so put it as best case scenario"
    D  entered values: D=0.53  fmt 0.00%
    E  =AVERAGE(D61,F61)   <- as written in E61  fmt 0.00%
        values: E=0.265
    F  entered values: F=0  fmt 0%
[62] C="Household size" | H="Citation" | I="medium" | J="1. HLI pain relief report 2. https://zimbabwe.opendataforafrica.org" | K="Quote from report: "As discussed earlier, we add a household spillover effect of 53% (like that we calculated for psychotherapy for depression; McGuire et al., 2022). We guess a household of two additional people. We assume a smaller household size than usual because household size tends to shrink with age (see Thomas et al., 2021; Rychtaříková & Akkerman, 2003)." Zimbabwe Data Portal (2022) indic…"
    D,F  entered values: D=4, F=2  fmt 0
    E  =GEOMEAN(D62,F62)   <- as written in E62  fmt 0
        values: E=2.828427125
[63] C="Total benefits from household spillover" | H="Citation"
    D:F  =D57*D61*D62   <- as written in D63  fmt #,##0
        values: D=25515701.03, E=178301.5335, F=0
[65] C="negative indirect effects"
[68] C="Time"
    E  =SQRT(D68*F68)   <- as written in E68
        values: E=0
[69] C="Time for which the effects of the intervention remains (Years)" | H="totally made up" | K="Not utilized in calculations, since we take the per patient perspective"
    D,F  entered values: D=0.9, F=0.1
    E  =SQRT(D69*F69)   <- as written in E69
        values: E=0.3
[70] C="Annual discount rate" | H="RTM told me to use this number" | K="Not utilized in calculations, since we take the per patient perspective"
    D:F  entered values: D=0.04, E=0.04, F=0.04  fmt 0%
[72] C="Total benefits over time" | H="Calculation"
    D:F  =D57+D63   <- as written in D72  fmt #,##0
        values: D=37551409.07, E=416184.9739, F=2526.034426
[74] C="Costs (during pilot over course of implementation)" | D="Best case" | E="Geom. mean" | F="Worst case" | G="Country 1" | H="Type of input" | J="Citation for input" | K="Comments/Uncertainties"
[75] C="Cost of training health workers to deliver guideline-aligned palliative care"
[76] C="Cost to train a single health worker for a short course to learn the basics of PC" | H="Citation" | I="medium" | J="Hospice Africa - 5 day short course" | K="I use their quoted price of 100,000 Ugandan shillings = 25.06 EUR per learner (as of 30 Oct 2023) as the geom. mean., assuming they are not making a profit"
    D:F  entered values: D=20, E=25, F=30  fmt [$$]#,##0.00
[77] C="Revenue from training program per health worker" | H="Value input" | K="I use Hospice Africa's course price"
    D,F  entered values: D=20, F=0  fmt [$$]#,##0.00
    E  =AVERAGE(D77,F77)   <- as written in E77  fmt [$$]#,##0.00
        values: E=10
[78] C="Cost to train a single health worker - after including revenue" | H="Value input"
    D:F  =D76-D77   <- as written in D78  fmt [$$]#,##0.00
        values: D=0, E=15, F=30
[79] C="Number of health workers enrolled in a course" | H="Value input" | I="low" | K="I made this up"
    D,F  entered values: D=100, F=20  fmt #,##0
    E  =SQRT(D79*F79)   <- as written in E79  fmt #,##0
        values: E=44.72135955
[80] C="Number of courses offered in a year" | H="Value input" | I="low" | K="I made this up. Once a quarter sounds manageable for a small nonprofit"
    D:F  entered values: D=4, E=4, F=4  fmt #,##0
[81] C="Total number of health workers trained to deliver PC in a year" | H="Calculation" | I="high"
    D:F  =D80*D79   <- as written in D81  fmt #,##0
        values: D=400, E=178.8854382, F=80
[82] C="Total cost to train health workers to deliver PC in a year" | H="Calculation" | I="high"
    D:F  =D81*D78   <- as written in D82  fmt [$$]#,##0.00
        values: D=0, E=2683.281573, F=2400
[83] C="Years of operation for the organisation" | H="Value input" | K="You can change this number as you see fit"
    D:F  =D111   <- as written in D83  fmt #,##0
        values: D=5, E=5, F=5
    G  entered values: G=5  fmt #,##0
[84] C="Total number of health workers trained to deliver PC over lifetime" | H="Calculation" | I="high"
    D:F  =D83*D81   <- as written in D84  fmt #,##0
        values: D=2000, E=894.427191, F=400
[85] C="Total health worker training costs over lifetime" | H="Calculation" | I="high" | K="Seems small compared to the other cost line items below"
    D:F  =D83*D82   <- as written in D85  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=0, E=13416.40786, F=12000
    G  =G80*(G79+G78+G77)   <- as written in G85  (pattern 2 of 2 in this row)  fmt [$£-809]#,##0.00
        values: G=0
[86] M="This part should be in the benefits section"
[87] C="Cost of product"
[88] B="ongoing" | C="Cost of PC products besides drugs (per unit)" | H="Citation"
[89] B="ongoing" | C="Cost of pain medication (per patient per year)" | H="Citation" | I="low" | J="MSH price guide 2015" | K="Upper bound: Lancet Commission reports "$0.78 USD per capita per year" in LMICs. This seems absurd and unreasonable. We do not trust this number. Lower bound: This is what HLI uses for their BOTEC on palliative care opioid supply. They cite "$8 per patient per 90 days", which I convert to a daily price. I simply double the unit price for the worst case scenario"
    D  =GOOGLEFINANCE("CURRENCY:USDEUR")*0.78   <- Google-only formula recovered from the export wrapper, as in D89; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt [$$]#,##0.00
        values: D=0.7283172
    E  =SQRT(D89*F89)   <- as written in E89  (pattern 2 of 3 in this row)  fmt [$$]#,##0.00
        values: E=4.697247415
    F  =GOOGLEFINANCE("CURRENCY:USDEUR")*(8/90)*365   <- Google-only formula recovered from the export wrapper, as in F89; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt [$$]#,##0.00
        values: F=30.29467556
[90] H="Citation" | I="high"
[91] B="periodic" | C="Cost of delivery of product (per unit)" | H="Estimated Input" | I="low" | K="Made-up figures. Worst case, delivery is assumed to be same cost as pain meds"
    D  entered values: D=0  fmt [$$]#,##0.00
    E  =E89*0.5   <- as written in E91  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: E=2.348623707
    F  =F89   <- as written in F91  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: F=30.29467556
[92] C="Total cost per patient per year" | H="Citation" | K="Not really 365 units, but 365 days per year"
    D:F  =D88+D89+D91   <- as written in D92  fmt [$$]#,##0.00
        values: D=0.7283172, E=7.045871122, F=60.58935111
[93] C="Annual budget for PC products" | H="Value input" | K="You can change this number as you see fit. It determines the number of patients receiving PC products"
    D:F  entered values: D=100000, E=100000, F=100000  fmt [$$]#,##0.00
[94] C="Number of patients receiving PC products in a year" | H="Calculation" | I="high"
    D:F  =D93/D92   <- as written in D94  fmt #,##0
        values: D=137302.8126, E=14192.70921, F=1650.455041
[95] C="Years of operation for the organisation" | H="Value input" | K="You can change this number as you see fit"
    D:F  =D111   <- as written in D95  fmt #,##0
        values: D=5, E=5, F=5
    G  entered values: G=5  fmt #,##0
[96] C="Total PC product costs over lifetime" | H="Calculation"
    D:F  =D95*D93   <- as written in D96  (pattern 1 of 2 in this row)  fmt [$£-809]#,##0.00
        values: D=500000, E=500000, F=500000
    G  =G92*(G91+G89+G88)   <- as written in G96  (pattern 2 of 2 in this row)  fmt [$£-809]#,##0.00
        values: G=0
[99] C="Organisational costs"
[100] B="once" | C="Cost to identify region & establish referral network"
[101] B="once/peroidic" | C="Cost for policy work (=wage of employee?)"
[102] B="periodic?" | C="Cost of making local community aware of intervention" | K="unclear if needed"
[103] B="periodic" | C="Cost of training local healthcare workers"
[104] B="ongoing" | C="Cost for operating in region"
[106] B="once" | C="additional cost as buffer"
[108] C="Cost suggested by CE/RTP"
[109] B="once" | C="Fixed charity start-up costs" | H="RTM told me to use this number" | K="Includes costs to identify region for intervention, developing and/or distributing knowledge-sharing materials and other initial activities in the ToC."
    D  entered values: D=125000  fmt [$$]#,##0.00
    E  =GEOMEAN(D109,F109)   <- as written in E109  (pattern 1 of 3 in this row)  fmt [$$]#,##0.00
        values: E=176776.6953
    F  =D109*2   <- as written in F109  (pattern 2 of 3 in this row)  fmt [$$]#,##0.00
        values: F=250000
    G  =E109   <- as written in G109  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: G=176776.6953
[110] B="periodic" | C="Ongoing annual charity costs/organisational overhead costs" | H="RTM told me to use this number" | K="Includes cost of medications, subsidizing staff wages(?), transportation to homes for care, materials for at-home kits, among other perpetual costs."
    D  entered values: D=250000  fmt [$$]#,##0.00
    E  =GEOMEAN(D110,F110)   <- as written in E110  (pattern 1 of 3 in this row)  fmt [$$]#,##0.00
        values: E=353553.3906
    F  =D110*2   <- as written in F110  (pattern 2 of 3 in this row)  fmt [$$]#,##0.00
        values: F=500000
    G  =E110   <- as written in G110  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: G=353553.3906
[111] C="Years of operation for the organisation" | H="Value input" | K="You can change this number as you see fit"
    D:G  entered values: D=5, E=5, F=5, G=5  fmt #,##0
[112] C="Total organisational costs over lifetime" | H="Calculation"
    D:G  =D109+(D111-1)*D110   <- as written in D112  fmt [$$]#,##0.00
        values: D=1125000, E=1590990.258, F=2250000, G=1590990.258
[114] C="Total costs without counterfactual adjustments" | H="Calculation"
    D:F  =D112+D96+D85   <- as written in D114  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=1625000, E=2104406.666, F=2762000
    G  =G112+G96   <- as written in G114  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=1590990.258
[116] C="Discount of cost based on who is paying"
[117] C="Costs covered by philanthropic actors / the Charity (%)" | H="Citation"
    D,F  entered values: D=100, F=100  fmt #,##0.00
    E  =SQRT(D117*F117)   <- as written in E117  fmt #,##0.00
        values: E=100
[118] C="Discount of philanthropic money" | H="RTM told me to use this number" | K="Explanation of discount in comment"
    D:G  entered values: D=1, E=1, F=1, G=1
[119] C="Total cost based on who is paying" | H="Calculation"
[122] C="Counterfactual costs of employees"
[123] C="Counterfactual impact of employees per year" | H="RTM told me to use this number"
    D,F  entered values: D=1000, F=50000  fmt [$$]#,##0.00
    E  =GEOMEAN(D123,F123)   <- as written in E123  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: E=7071.067812
    G  =E123   <- as written in G123  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=7071.067812
[124] C="Number of Founders" | H="RTM told me to use this number"
    D:F  entered values: D=2, E=2, F=2  fmt #,##0
    G  =E124   <- as written in G124  fmt #,##0
        values: G=2
[125] C="Countefactual impact of employees per year (might be zero?)"
    D:G  entered values: D=0, E=0, F=0, G=0  fmt #,##0
[126] C="Number of employees"
[127] C="Time costs of volunteering (per hour)" | H="RTM told me to use this number"
    D,F  entered values: D=10, F=20  fmt [$$]#,##0.00
    E  =GEOMEAN(D127,F127)   <- as written in E127  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: E=14.14213562
    G  =E127   <- as written in G127  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: G=14.14213562
[128] C="Number of volunteers" | H="RTM told me to use this number"
    D,F  entered values: D=2, F=4  fmt #,##0
    E  =GEOMEAN(D128,F128)   <- as written in E128  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=2.828427125
    G  =E128   <- as written in G128  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=2.828427125
[129] C="Number of hours per volunteer per year" | H="RTM told me to use this number"
    D:G  =5*52   <- as written in D129  fmt #,##0
        values: D=260, E=260, F=260, G=260
[130] C="Total cost of employees per year" | H="Calculation"
    D:G  =D123*D124 +D127 * D128 *D129   <- as written in D130  fmt [$$]#,##0.00
        values: D=7200, E=24542.13562, F=120800, G=24542.13562
[131] C="Years of operation for the organisation" | H="Value input" | K="You can change this number as you see fit"
    D:G  entered values: D=5, E=5, F=5, G=5  fmt #,##0
[132] C="Total employee costs over lifetime" | H="Calculation"
    D:F  =D131*D130   <- as written in D132  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=36000, E=122710.6781, F=604000
    G  =G129+(G131-1)*G130   <- as written in G132  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=98428.54249
[134] C="Total costs with counterfactual adjustments" | H="Calculation"
    D:F  =D114+D132   <- as written in D134  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=1661000, E=2227117.344, F=3366000
    G  =G114+G130   <- as written in G134  (pattern 2 of 2 in this row)  fmt [$£-809]#,##0
        values: G=1615532.393
[136] C="Cost-effectiveness estimate" | D="Best case" | E="Geom. mean" | F="Worst case" | G="Country 1" | H="Type of input" | J:K="Citation for input"
[137] C="Total costs (monetary)" | H="Calculation" | I="medium" | K="Real numbers"
    D:G  =D134   <- as written in D137  fmt [$$]#,##0.00
        values: D=1661000, E=2227117.344, F=3366000, G=1615532.393
[138] C="Total benefits (in reduced SHS days)" | H="Calculation" | K="Real numbers"
    D:G  =D72   <- as written in D138  fmt #,##0
        values: D=37551409.07, E=416184.9739, F=2526.034426, G=
[139] C="Cost per reduced SHS day" | H="Calculation" | I="low"
    D:G  =D137/D138   <- as written in D139  fmt [$$]#,##0.00
        values: D=0.04423269436, E=5.351268026, F=1332.523407, G=#DIV/0!
```
