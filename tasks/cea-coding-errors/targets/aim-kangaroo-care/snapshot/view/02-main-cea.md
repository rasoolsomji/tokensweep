# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies"
[2] A="Description of intervention"
[3] A="We are modelling a new charity working to embed kangaroo care (KC) capacity in existing hospitals. This includes the provision of KC chairs, KC wraps, backrests, weighing machines, training costs, hiring and facility management costs, and monitoring and evaluation costs. We rely on cost and adherence data from Ansh's pilot where appropriate. Note that this model relies on Ansh's pilot data where t…"
[4] A="Geographic focus:" [note] | B="Pakistan"
[5] A="Beneficiary – this CEA models the costs effect and reach per:" [note] | B="[person]"
[6] A="Impact – this CEA models the impact in terms of:" | B="[DALY]"
[9] A="Costs of intervention"
[11] A="1. FIXED COSTS"
[12] A="[Subheading]"
[13] A="Fixed costs in [first] year [Suggest: $130,000]" | C="$" | D="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k"
    B  entered values: B=130000  fmt [$$]#,##0
[14] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$"
    B  entered values: B=280000  fmt [$$]#,##0
[15] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[17] A="2. VARIABLE CHARITY COSTS"
[18] A="Costs per LBW infant"
[19] A="Number of babies reached per hospital" | C="babies" | D="Data from Ansh pilot" | E="https://forum.effectivealtruism.org/posts/hTEaKau8D4Ah3NPcu/introducing-ansh-a-charity-entrepreneurship-incubated#Cost_Effectiveness_"
    B  entered values: B=1200  fmt #,##0
[20] A="Set up costs (equipment and training)" | C="$/hospital" | D="Data from Ansh pilot" | E="https://forum.effectivealtruism.org/posts/hTEaKau8D4Ah3NPcu/introducing-ansh-a-charity-entrepreneurship-incubated#Cost_Effectiveness_"
    B  entered values: B=4500  fmt [$$]#,##0
[21] A="Number of years equipment and training lasts" | C="years" | D="Assuming the same as in GiveWell BOTEC" | E="https://docs.google.com/spreadsheets/d/1e2AoW8EBNJLUymWAqEdbcdb1aa3dfIFdL3xT2Jb99O8/edit?gid=776984558#gid=776984558"
    B  entered values: B=3  fmt #,##0
[22] A="Set up costs" | C="$/hospital/year"
    B  =B20/B21   <- as written in B22  fmt #,##0
        values: B=1500
[23] A="Hiring and facility management costs" | C="$/hospital/year" | D="Data from Ansh pilot" | E="https://forum.effectivealtruism.org/posts/hTEaKau8D4Ah3NPcu/introducing-ansh-a-charity-entrepreneurship-incubated#Cost_Effectiveness_"
    B  entered values: B=60000  fmt [$$]#,##0
[24] A="M&E costs" | C="$/hospital/year" | D="Data from Ansh pilot" | E="https://forum.effectivealtruism.org/posts/hTEaKau8D4Ah3NPcu/introducing-ansh-a-charity-entrepreneurship-incubated#Cost_Effectiveness_"
    B  entered values: B=7200  fmt [$$]#,##0
[25] C="$/person/year"
    A  ="Cost of intervention per "&$B$5   <- as written in A25  (pattern 1 of 2 in this row)
        values: A=Cost of intervention per [person]
    B  =SUM(B22:B24)/B19   <- as written in B25  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: B=57.25
[27] A="Note: costs to government (or other charities) are captured in the section below (not here)"
[29] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[30] A="Total fixed costs when at scale" | C="$"
    B  =B14   <- as written in B30  fmt [$$]#,##0
        values: B=280000
[31] A="Total variable cost per person per year" | C="$"
    B  =B25   <- as written in B31  fmt [$$]#,##0
        values: B=57.25
[34]
    A  ="Effects per "&$B$5   <- as written in A34
        values: A=Effects per [person]
[35] A="Key assumptions / data"
[36] A="One year of doubled consumption to DALYs [fixed]" | C="ratio"
    B  =1/2.5   <- as written in B36  fmt #,##0.0
        values: B=0.4
[37] A="Discount rate for impacts [1.4% for health, 4% for income/other]" | C="% discounted"
    B  entered values: B=0.014  fmt 0.0%
[39] A="Mortality and morbidity effects"
[40] A="Mortality effects"
[41] A="Estimate 1 - Baseline neonatal mortality rate" | C="Mortality rate" | D="Periurban setting - Bangladesh / Retrospective Cohort Study (n=776)" | E="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2566474/"
    B  entered values: B=0.133  fmt 0.0%
[42] A="Estimate 2 - Baseline neonatal mortality rate" | C="Mortality rate" | D="Community-based - South Ethiopia / Mixed-method (n=885)" | E="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6541952/"
    B  entered values: B=0.111  fmt 0.0%
[43] A="Estimate 3 - Baseline neonatal mortality rate" | C="Mortality rate" | D="Public Hospitals - Ethiopia / Prospective Cohort Study (n=216)" | E="https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0238629"
    B  entered values: B=0.083  fmt 0.0%
[44] A="Estimate 4 - Baseline neonatal mortality rate" | C="Mortality rate" | D="Meta-analysis" | E="https://doi.org/10.1016/S0035-9203(01)90082-3"
    B  entered values: B=0.152  fmt 0.0%
[45] A="Risk of death for low birth weight babies" | C="Risk of death" | D="Weighted low birth weight counterfactual mortality. Weighted average of 4 estimates ((Weighted (by n) average of estimates 1-3 + Estimate 4) / 2)"
    B  =AVERAGE(((B41*776)+(B42*885)+(B43*216))/(776+885+216),B44)   <- as written in B45  fmt 0.00%
        values: B=0.134436601
[46] A="Estimate 1 - Mortality reduction effect due to KC (by 28 days)" | C="Mortality reduction" | D=""Compared to conventional care, KMC significantly reduced the risks of mortality (relative risk [RR] 0.68; 95% CI 0.53 to 0.86; 11 trials, 10505 infants; high certainty evidence) at discharge or 28 days of age" (n=10,505 infants)" | E="https://gh.bmj.com/content/8/6/e010728"
    B  entered values: B=0.32  fmt 0%
[47] A="Estimate 2 - Mortality reduction effect due to KC (by 28 days)" | C="Mortality reduction" | D=""Kangaroo care could reduce the primary clinical outcome of mortality between enrollment and 28 days (RR: 0.80, 95% Cl: 0.71–0.91, p < 0.01)." (n=17,668)" | E="https://doi.org/10.3389%2Ffped.2023.1067183"
    B  entered values: B=0.2  fmt 0%
[48] A="Estimate 3 - Mortality reduction effect due to KC (by 28 days)" | C="Mortality reduction" | D=""Kangaroo care resulted in significantly lower mortality (OR: 0.65, 95% CI: 0.44-0.97, p = 0.03) in the short term (within 2 months, I2 = 71%)" (n=19,980)" | E="https://doi.org/10.17219/acem/153417"
    B  entered values: B=0.35  fmt 0%
[49] A="Estimate 4 - Mortality reduction effect due to KC (by 28 days)" | C="Mortality reduction" | D=""From randomisation to 28 days, 119 (11.3%) of 1,051 neonates in the intervention group [KC] and 134 (12.8%) of 1,049 neonates in the control group died (RR 0.88 [0.71-1.09]; p=0.23).” (n=2100)" | E="https://doi.org/10.1016/s0140-6736(24)00064-3"
    B  entered values: B=0.12  fmt 0%
[50] A="Mortality reduction effect due to KC (by 28 days)" | C="Mortality reduction" | D="Weighted mortality reduction effect due to KC. Weighted average of 4 estimates (Weighted by n)"
    B  =(B46*10505+B47*17668+B48*19980+B49*2100)/(10505+17668+19980+2100)   <- as written in B50  fmt 0.0%
        values: B=0.2813802161
[51] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change" | D="Small downward adjustment for varied risk of bias but overall we believe that there is strong evidence that KC reduces neonatal mortality."
    B  entered values: B=-0.2  fmt 0%
[52] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change" | D="The studies are comparing KC with incubator care but in the hospitals we will be targeting this will not be the counterfactual care so we would expect the effect size to be higher."
    B  entered values: B=0.3  fmt 0%
[53] A="[Discounted effect size]" | C="e.g. DALYs"
    B  =B50*(1+B51)*(1+B52)   <- as written in B53  fmt 0.0%
        values: B=0.2926354248
[54] A="DALYs per neonatal death averted" | C="DALYs" | D="Standard input - DALYs averted when age of death is 0" | E="https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJC4/edit#gid=324518670"
    B  ='Data Standard inputs tools re'!B30   <- as written in B54  fmt #,##0.00
        values: B=33.07
[55] A="Morbidity effects"
[56] A="Estimate 1 - Morbidity reduction effect due to KC" | C="Morbidity reduction" | D="As a best guess, we take the reduction in the risk of sepsis - "There was a 15% reduction in severe infection/sepsis at the latest follow-up (RR 0.85, 95% CI 0.79 to 0.92; 9 trials, 9847 infants; moderate certainty evidence)" (n=9847)" | E="https://www.medrxiv.org/content/10.1101/2022.09.14.22279053v1.full.pdf"
    B  entered values: B=0.15  fmt 0%
[57] A="Estimate 2 - Morbidity reduction effect due to KC" | C="Morbidity reduction" | D="Again we focus on the reduction in the risk of sepsis - "KC had a varying degree of benefits on the mean duration of hospital stay (SMD: −0.96, 95% Cl: −1.02–0.90, p < 0.001), hypothermia (RR: 0.45, 95% Cl: 0.27–0.75, p < 0.01), and sepsis (RR: 0.79, 95% Cl: 0.70–0.89, p < 0.001)” (n=3556)" | E="https://doi.org/10.3389%2Ffped.2023.1067183"
    B  entered values: B=0.21  fmt 0%
[58] A="Morbidity reduction effect due to KC" | C="Morbidity reduction" | D="Weighted morbidity reduction effect due to KC. Weighted average of 2 estimates (Weighted by n)"
    B  =(B56*9847+B57*3556)/(9847+3556)   <- as written in B58  fmt 0%
        values: B=0.1659188241
[59] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change" | D="Small downward adjustment for varied risk of bias but overall we believe that there is strong evidence that KC reduces neonatal mortality."
    B  entered values: B=-0.2  fmt 0%
[60] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change" | D="The studies are comparing KC with incubator care but in the hospitals we will be targeting this will not be the counterfactual care so we would expect the effect size to be higher."
    B  entered values: B=0.3  fmt 0%
[61] A="[Discounted effect size]" | C="e.g. DALYs"
    B  =B58*(1+B59)*(1+B60)   <- as written in B61  fmt 0.0%
        values: B=0.1725555771
[62] A="Disability weight of being LBW" | C="Disability weight" | D="Disability weight for "Low birth weight - All sequelae"" | E="GLOBAL BURDEN OF DISEASE 2004 UPDATE: DISABILITY WEIGHTS FOR DISEASES AND CONDITIONS"
    B  entered values: B=0.106  fmt #,##0.00
[63] C="years" | E="https://ourworldindata.org/life-expectancy"
    A  ="Life expectancy in "&B4   <- as written in A63
        values: A=Life expectancy in Pakistan
    B  entered values: B=66.1  fmt #,##0.0
[64] A="Morbidity and developmental impact of LBW (DALYs)" | C="DALYs"
    B  =B62*B63   <- as written in B64  fmt #,##0.00
        values: B=7.0066
[65] A="Interim result"
[66] C="DALYs"
    A  ="Impact per "&$B$5&" per year"   <- as written in A66  (pattern 1 of 2 in this row)
        values: A=Impact per [person] per year
    B  =(B45*B53*B54)+(B61*B64)   <- as written in B66  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=2.510031861
[67] A="Timing of effect"
[68] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note]
    B  entered values: B=1  fmt 0
[69] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  entered values: B=0
[70]
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A70  (pattern 1 of 2 in this row)
        values: A=Value of impact in year of intervention …
    B  =IF(B68="ongoing", B66/B$37, B66*((1-(1-B$37)^B68))/(B$37)) *(1-B$37)^(B69)   <- as written in B70  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=2.510031861
[72] A="Costs/Disbenefits to beneficiaries"
[73]
    A  ="Health disbenefits per "&$B$5&" per year"   <- as written in A73  (pattern 1 of 2 in this row)
        values: A=Health disbenefits per [person] per year
    B  entered values: B=0  fmt #,##0
    C  ="DALY/"&$B$5&"/year"""   <- as written in C73  (pattern 2 of 2 in this row)
        values: C=DALY/[person]/year"
[75] A="Total impact per person per year"
[76] A="Total net [health/consumption] impact per person per year"
    B  =B70-B73   <- as written in B76  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=2.510031861
    C  ="[DALY]/"&$B$5&"/year"""   <- as written in C76  (pattern 2 of 2 in this row)
        values: C=[DALY]/[person]/year"
[79] A="Reach of intervention"
[81]
    A  ="Number of "&$B$5&"s can reach a year when at scale"   <- as written in A81
        values: A=Number of [person]s can reach a year whe…
[82] A="Number of babies reached per hospital per year" | C="[person]s" | D="Data from Ansh pilot" | E="https://forum.effectivealtruism.org/posts/hTEaKau8D4Ah3NPcu/introducing-ansh-a-charity-entrepreneurship-incubated#Cost_Effectiveness_"
    B  entered values: B=1200  fmt #,##0
[83] A="Number of hospitals that can be reached at scale" | C="hospitals" | D="Best guess based on conversations with implementers"
    B  entered values: B=15  fmt #,##0
[84] A="Number of babies reached per year at scale"
    B  =B82*B83   <- as written in B84  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=18000
    C  =$B$5&"s/year"   <- as written in C84  (pattern 2 of 2 in this row)
        values: C=[person]s/year
[85] A="Reach of intervention"
[86] A="Low birth weight prevalence" | C="% of babies" | D="Do not need to discount for this – 1,200 is the number of babies receiving the intervention"
    B  entered values: B=1  fmt 0%
[87] A="Expected KC initiation" | C="% of babies" | D="Do not need to discount for this – 1,200 is the number of babies receiving the intervention"
    B  entered values: B=1  fmt 0%
[88] A="Expected adherence to >8 hours skin-to-skin contact" | C="% of babies" | D="70% of babies in Ansh's pilots receiving >8 hours of skin-to-skin contact at one month follow up and most KC studies are based on a minimum duration of 8 hours of contact" | E="https://forum.effectivealtruism.org/posts/hTEaKau8D4Ah3NPcu/introducing-ansh-a-charity-entrepreneurship-incubated#Cost_Effectiveness_"
    B  entered values: B=0.7  fmt 0%
[90]
    A  ="Total number of "&$B$5&"s can reach a year when at scale"   <- as written in A90
        values: A=Total number of [person]s can reach a ye…
[91]
    A  ="Number of "&$B$5&"s reached per year, at scale"   <- as written in A91  (pattern 1 of 3 in this row)
        values: A=Number of [person]s reached per year, at…
    B  =B84*B86*B87*B88   <- as written in B91  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=12600
    C  =$B$5&"s/year"   <- as written in C91  (pattern 3 of 3 in this row)
        values: C=[person]s/year
[94] A="Interim Result 1 – cost effectiveness, at scale, assume success, ignoring counterfactuals"
[95] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B  =B91   <- as written in B95  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=12600
    C  =$B$5&"s/year"""   <- as written in C95  (pattern 2 of 2 in this row)
        values: C=[person]s/year"
[96] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B  =B$30+B$31*B84   <- as written in B96  fmt [$$]#,##0
        values: B=1310500
[97] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B  =B$76*B95   <- as written in B97  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=31626.40144
    C  =$B$6&"/year"   <- as written in C97  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[98] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B96/B97   <- as written in B98  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=41.43689893
    C  ="$/"&$B$6   <- as written in C98  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[99] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B  =1000*(1/B98)   <- as written in B99  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=24.13308008
    C  =$B$6&"/$1000"   <- as written in C99  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[103] A="Tractability & counterfactuals"
[104] A="Probability of success etc"
[105] A="Probability of success [suggest: 90% for direct, 25% for policy]" [note] | C="%"
    B  entered values: B=0.7  fmt 0%
[106] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=4
[107] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0  fmt 0%
[108] A="Counterfactuals due to change happening anyway"
[109] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="0% for direct charity and also already accounting for baseline coverage of KC below"
    B  entered values: B=0  fmt 0%
[110] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B109)),"never")   <- as written in B110  fmt 0.0
        values: B=never
[111] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B106&"yrs"   <- as written in A111  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B109)^B106   <- as written in B111  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0
[112] C="%"
    A  =" In case useful: Total prob. change happens within "&B106&"yrs"   <- as written in A112  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B105)*(1-B109)^B106   <- as written in B112  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.7
[113]
    A  ="Counterfactuals due to treating "&B5&"s who would get treatment anyway"   <- as written in A113
        values: A=Counterfactuals due to treating [person]…
[114] A="Baseline coverage of KC" | C="%" | D="This is an extremely rough proxy, based on the report % of newborns who were put immediately after birth on the skin of the mother's chest" | E="Pakistan Demographic and Health Survey 2017-18 [FR354]"
    B  entered values: B=0.11  fmt 0.0%
[115] A="Percent reached who would receive treatment if no new charity" | C="%" | D="Baseline coverage of KC * expected adhereance to >8 hours skin-to-skin contact. This is likely too optimistic as I would expect mothers to be much less likely to spend >8 hours with skin-to-skin contact without this intervention." | E="<- Have I accounted for this correctly in the results below interim results 2?" | F="I think this seems fine - get a second check on this from Filip"
    B  =B114*B88   <- as written in B115  fmt 0.0%
        values: B=0.077
[117] A="Interim Result 2 – cost effectiveness, at scale"
[118] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =B$98*1/(B$105*(1-B$111-B115))   <- as written in B118  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=64.13387854
    C  ="$/"&$B$6   <- as written in C118  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[119] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B118)   <- as written in B119  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=15.59238304
    C  =$B$6&"/$1000"   <- as written in C119  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[123] A="Timing to scale and discounting"
[124] A="This section provides a check on the timeline, below. The timeline is easier to read and understand and should give the same result. As such keep some of the calcualtions here hidden."
[126] A="Timing for fixed costs"
[127] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
    B  entered values: B=0.04  fmt 0.0%
[128] A="Period [1] – scaling costs"
[129] A="Cost period begins in year __ [fixed]" | C="Year"
    B  entered values: B=1  fmt #,##0
[130] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
    B  entered values: B=3  fmt #,##0
[131] A="Costs at period start" | C="$" | E="-"
    B  =B$13   <- as written in B131  fmt [$$]#,##0
        values: B=130000
[132] A="Costs at period end" | C="$"
    B  =B$14   <- as written in B132  fmt [$$]#,##0
        values: B=280000
[133] A="Step1: Increase per year" | C="$"
    B  =(B132-B131)/(B130-B129)   <- as written in B133  fmt [$$]#,##0
        values: B=75000
[134] A="Step2: Total length of period" | C="years"
    B  =B130-B129+1   <- as written in B134  fmt #,##0.00
        values: B=3
[135] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$127)^B134   <- as written in B135  fmt 0.00%
        values: B=0.884736
[136] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B131*((1-B135)) + B133*((1-B135)/(B$127)-1-(B134-1)*B135)) /(B$127))   <- as written in B136  fmt [$$]#,##0
        values: B=584848
[137] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B136*(1-B$127)^(B129-1)   <- as written in B137  fmt [$$]#,##0
        values: B=584848
[138] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B131*((1-(1-B$127)^(B130-B129+1))) + ((B132-B131)/(B130-B129))*((1-(1-B$127)^(B130-B129+1))/(B$127)-1-((B130-B129+1)-1)*(1-B$127)^(B130-B129+1))) /(B$127)) *(1-B$127)^(B129-1)   <- as written in B138  fmt [$$]#,##0
        values: B=584848
[139] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$106<B129,0, IF(B$106>B130,B138, ((B131*((1-(1-B$127)^(B$106-B129+1))) + B133*((1-(1-B$127)^(B$106-B129+1))/(B$127)-1-((B$106-B129+1)-1)*(1-B$127)^(B$106-B129+1))) /(B$127)) *(1-B$127)^(B129-1) ))   <- as written in B139  fmt [$$]#,##0
        values: B=584848
[140] A="Period [2] – ongoing costs"
[141] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
    B  =B$130+1   <- as written in B141  fmt #,##0
        values: B=4
[142] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year"
    B  entered values: B=16
[143] A="Costs each year over period are" | C="$/year"
    B  =B$14   <- as written in B143  fmt [$$]#,##0
        values: B=280000
[144] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B142="ongoing", B143/B$127, B143*((1-(1-B$127)^B142))/(B$127)) - B143*((1-(1-B$127)^(B141-1)))/(B$127))   <- as written in B144  fmt [$$]#,##0
        values: B=2550331.527
[145] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$106<B141,0,IF(B$106>=B142,B144, ( B143*((1-(1-B$127)^B$106))/(B$127) - B143*((1-(1-B$127)^(B141-1)))/(B$127) )))   <- as written in B145  fmt [$$]#,##0
        values: B=247726.08
[147] A="Fixed costs: Other – one off costs"
    B  =IF(B$15=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B147  fmt #,##0
        values: B=← You have $0 one-off costs so can ignor…
[148] A="Costs are spread out starting in year __" | C="Year"
    B  entered values: B=2
[149] A="Costs are spread out ending in year __" | C="Year"
    B  entered values: B=2
[150] A="Costs each year over period are"
    B  =B$15/(B149-B148+1)   <- as written in B150  fmt [$$]#,##0
        values: B=0
[151] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B149="ongoing", B150/B$127, B150*((1-(1-B$127)^B149))/(B$127)) - B150*((1-(1-B$127)^(B148-1)))/(B$127))   <- as written in B151  fmt [$$]#,##0
        values: B=0
[152] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$106<B148,0,IF(B$106>=B149,B151, ( #REF!*((1-(1-B$127)^B$106))/(B$127) - #REF!*((1-(1-B$127)^(B148-1)))/(B$127) )))   <- as written in B152  fmt [$$]#,##0
        values: B=0
[154] A="Timing for impacts and variable costs"
[155] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%" | D="N/A"
    B  entered values: B=0  fmt 0%
[156] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%" | D="N/A"
    B  entered values: B=0  fmt 0%
[157] A="Effective discount rate, for reach of costs over time" [note]
    B  =B$127   <- as written in B157  fmt 0.0%
        values: B=0.04
[158] A="Effective discount rate, for reach of impacts over time"
    B  =B$37+B$109+B$115-(B155+B156)   <- as written in B158  fmt 0.0%
        values: B=0.091
[159] A="Period [1] – initial scaling [scale increases each year]"
[160] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
    B  entered values: B=0  fmt #,##0
[161] A="Number of people reached in first year of period 1 [suggest: 0]" [note] | C="People"
    B  entered values: B=0  fmt #,##0
[162] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
    B  entered values: B=5  fmt #,##0
[163] A="Cost in first year of period"
    B  =B161*$B$25   <- as written in B163  fmt [$$]#,##0
        values: B=0
[164] A="Impact in frist year of period"
    B  =B161*B$76   <- as written in B164  fmt #,##0
        values: B=0
[165]
    A  ="Additional "&$B$5&"s reached per year when at scale"   <- as written in A165  (pattern 1 of 3 in this row)
        values: A=Additional [person]s reached per year wh…
    B  =B$91   <- as written in B165  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=12600
    C  =$B$5&"/year"   <- as written in C165  (pattern 3 of 3 in this row)
        values: C=[person]/year
[166]
    A  ="Additional "&$B$5&"s reached each year when scaling"   <- as written in A166  (pattern 1 of 3 in this row)
        values: A=Additional [person]s reached each year w…
    B  =(B165-B161)/(B162-B160)   <- as written in B166  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=2520
    C  =$B$5&"/year"   <- as written in C166  (pattern 3 of 3 in this row)
        values: C=[person]/year
[167] A="Additional cost each year when scaling" | C="$/year"
    B  =B$31*B166   <- as written in B167  fmt [$$]#,##0
        values: B=144270
[168] A="Additional impact each year when scaling"
    B  =B$76*B166   <- as written in B168  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6325.280289
    C  =$B$6&"/year"   <- as written in C168  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[169] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B163*((1-(1-B$157)^(B162-B160+1))) + B167*((1-(1-B$157)^(B162-B160+1))/(B$157)-1-((B162-B160+1)-1)*(1-B$157)^(B162-B160+1))) /(B$157)) *(1-B$157)^(B160-1)   <- as written in B169  fmt [$$]#,##0
        values: B=1943385.688
[170] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B107* IF(B$106<B160,0, IF(B$106>B162,B169, ((B$31*B161*((1-(1-B$157)^(B$106-B160+1))) + B167*((1-(1-B$157)^(B$106-B160+1))/(B$157)-1-((B$106-B160+1)-1)*(1-B$157)^(B$106-B160+1))) /(B$157)) *(1-B$157)^(B160-1) ))   <- as written in B170  fmt [$$]#,##0
        values: B=0
[171] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B164*((1-(1-B$158)^(B162-B160+1))) + B168*((1-(1-B$158)^(B162-B160+1))/(B$158)-1-((B162-B160+1)-1)*(1-B$158)^(B162-B160+1))) /(B$158)) *(1-B$158)^(B160-1)   <- as written in B171  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=74100.03978
    C  =$B$6   <- as written in C171  (pattern 2 of 2 in this row)
        values: C=[DALY]
[172] A="Period [2] – running at scale [scale is now constant each year]"
[173] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
    B  =B$162+1   <- as written in B173  fmt #,##0
        values: B=6
[174] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  =B$142   <- as written in B174  fmt #,##0
        values: B=16
[175] A="Annual number of people reached"
    B  =B$91   <- as written in B175  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=12600
    C  =$B$5&"/year"   <- as written in C175  (pattern 2 of 2 in this row)
        values: C=[person]/year
[176] A="Annual cost" | C="$/year"
    B  =B$31*B175   <- as written in B176  fmt [$$]#,##0
        values: B=721350
[177] A="Annual Impact"
    B  =B$76*B175   <- as written in B177  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=31626.40144
    C  =$B$6&"/year"   <- as written in C177  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[178] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B174="ongoing", B176/B$157, B176*((1-(1-B$157)^B174))/(B$157)) - B176*((1-(1-B$157)^(B173-1)))/(B$157))   <- as written in B178  fmt [$$]#,##0
        values: B=5319411.143
[179] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$107* IF(B$106<B173,0,IF(B$106>=B174,B178, ( B176*((1-(1-B$157)^B$106))/(B$157) - B176*((1-(1-B$157)^(B173-1)))/(B$157) ) ))   <- as written in B179  fmt [$$]#,##0
        values: B=0
[180] A="NPV of impact over period [assumes steady]"
    B  =(IF(B174="ongoing", B177/B$158, B177*((1-(1-B$158)^B174))/(B$158)) - B177*((1-(1-B$158)^(B173-1)))/(B$158))   <- as written in B180  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=140174.3746
    C  =$B$6   <- as written in C180  (pattern 2 of 2 in this row)
        values: C=[DALY]
[181] A="Total vairable costs"
[182] A="Total NPV of variable costs over period"
    B  =B$169+B$178   <- as written in B182  fmt [$$]#,##0
        values: B=7262796.831
[185] A="Total discounted costs accounting for chance of success"
[186] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$138+B$151+B$144+B$169+B$178   <- as written in B186  fmt [$$]#,##0
        values: B=10397976.36
[187] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$139+B$152+B$145+B$170+B$179   <- as written in B187  fmt [$$]#,##0
        values: B=832574.08
[188] A="Total expected cost per successful charity" | C="$"
    B  =B186+((1-B$105)/B$105)*B187   <- as written in B188  fmt [$$]#,##0
        values: B=10754793.82
[190] A="Total discounted costs and impact over time"
[191] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B188   <- as written in B191  fmt #,##0
        values: B=10754793.82
[192] A="Total impact, NPV"
    B  =B$171+B$180   <- as written in B192  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=214274.4144
    C  =$B$6   <- as written in C192  (pattern 2 of 2 in this row)
        values: C=[DALY]
[196] A="[OPTIONAL] Costs/savings to governments and other charities"
[197] A="↓ Hidden by default but reveal if you want to use ↓"
[198] A="1. KEY ASSUMPTIONS" [note]
[199] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[200] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[201] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[202] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[204] A="2. NON-CHARITY COSTS" [note]
[205] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[206] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[207] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$5&" per year"   <- as written in A207
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[209] A="3. NON-CHARITY COSTS TIMING"
[210] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[211] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B205*(1-B$127)^(B210-1)   <- as written in B211  fmt [$$]#,##0
        values: B=0
[212] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[213] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B174   <- as written in B213  fmt #,##0
        values: B=16
[214] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B213="ongoing", B206/B$127, B206*((1-(1-B$127)^B213))/(B$127)) - B206*((1-(1-B$127)^(B212-1)))/(B$127))   <- as written in B214  fmt [$$]#,##0
        values: B=0
[215] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$5&" per year"   <- as written in A215
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[216] A="Total variable costs (discounted)" [note] | C="$"
    B  =B207/B$31*B$182*(1-B$157)^B215   <- as written in B216  fmt [$$]#,##0
        values: B=0
[217] A="Total non-charity costs"
    B  =B216+B214+B211   <- as written in B217  fmt [$$]#,##0
        values: B=0
[219] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[220] A="Would this money have been spent anyway?" | B="Yes/no"
[221]
    A:B  =A109   <- as written in A221  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0
[222]
    A:B  =A110   <- as written in A222
        values: A=In case useful: Number yrs until 50%+ ch…, B=never
[223] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[225] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B107/2   <- as written in B225  fmt 0%
        values: B=0
[226] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B225*B217   <- as written in B226  fmt [$$]#,##0
        values: B=0
[227] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B217+((1-B$105)/B$105)*B226   <- as written in B227  fmt [$$]#,##0
        values: B=0
[229] A="5. RESULTS"
[230] A="Average consumption in country/location" | C="$"
    B  =(B201*(10^9)*B202)/(B200*(10^6))   <- as written in B230  fmt [$$]#,##0
        values: B=#DIV/0!
[231] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B217*B199/(B200*(10^6))   <- as written in B231  fmt [$$]#,##0.00
        values: B=#DIV/0!
[232] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B231/B230))/ln(2)   <- as written in B232  fmt 0.00000
        values: B=#DIV/0!
[233] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B232*(B200*10^6)   <- as written in B233  fmt 0
        values: B=#DIV/0!
[234] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B233*B$36   <- as written in B234  fmt 0
        values: B=#DIV/0!
[235]
    A  =$B$6&" total cost/benefit"   <- as written in A235  (pattern 1 of 3 in this row)
        values: A=[DALY] total cost/benefit
    B  =IF(C235="[DALY]",B234,IF(C235="[Consumption doublings]",B233,"please fill"))   <- as written in B235  (pattern 2 of 3 in this row)  fmt 0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C235  (pattern 3 of 3 in this row)
        values: C=[DALY]
[236] A="↑ Hidden by default but reveal if you want to use ↑"
[239] A="Results"
[242] A="Timeline check"
[243] A="Year" [note]
    B:AF  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, I=7, J=8, K=9, L=10, M=11, N=12, O=13, P=14, Q=15, R=16, S=17, T=18, U=19, V=20, W=21, X=22, Y=23, Z=24, AA=25, AB=26, AC=27, AD=28, AE=29, AF=30
    AG  entered values: AG=31  fmt ##" +"
[245] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:AF  =IF(C$243=$B$129,$B$131,IF(C$243>$B$129,IF($B$130>=C$243,B245+$B$133,0),0))   <- as written in C245  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: C=130000, D=205000, E=280000, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
    AG  =IF(AG$243=$B$129,$B$131,IF(AG$243>$B$129,IF($B$130>=AG$243,AE245+$B$133,0),0))   <- as written in AG245  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AG=0
[246] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:AG  =IF(C$243>=$B$141,IF(C$243<=$B$142,$B$143,0),0)   <- as written in C246  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=280000, G=280000, H=280000, I=280000, J=280000, K=280000, L=280000, M=280000, N=280000, O=280000, P=280000, Q=280000, R=280000, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[247] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:AG  =IF(C$243>=$B$148,IF(C$243<=$B$149,$B$150,0),0)   <- as written in C247  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[248] A="Total fixed costs"
    B:AG  =SUM(B245:B247)   <- as written in B248  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=280000, F=280000, G=280000, H=280000, I=280000, J=280000, K=280000, L=280000, M=280000, N=280000, O=280000, P=280000, Q=280000, R=280000, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[249] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:AF  =IF(C$243=$B$160,$B$163,IF(C$243>$B$160,IF($B$162>=C$243,B249+$B$167,0),0))   <- as written in C249  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: C=144270, D=288540, E=432810, F=577080, G=721350, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
    AG  =IF(AG$243=$B$160,$B$163,IF(AG$243>$B$160,IF($B$162>=AG$243,AE249+$B$167,0),0))   <- as written in AG249  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AG=0
[250] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:AG  =IF(C$243>=$B$173,IF(C$243<=$B$174,$B$176,0),0)   <- as written in C250  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=721350, I=721350, J=721350, K=721350, L=721350, M=721350, N=721350, O=721350, P=721350, Q=721350, R=721350, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[251] A="Total Variable costs"
    B:AG  =SUM(B249:B250)   <- as written in B251  fmt [$$]#,##0
        values: B=0, C=144270, D=288540, E=432810, F=577080, G=721350, H=721350, I=721350, J=721350, K=721350, L=721350, M=721350, N=721350, O=721350, P=721350, Q=721350, R=721350, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[252] A="Total costs"
    B:AG  =B248+B251   <- as written in B252  fmt [$$]#,##0
        values: B=0, C=274270, D=493540, E=712810, F=857080, G=1001350, H=1001350, I=1001350, J=1001350, K=1001350, L=1001350, M=1001350, N=1001350, O=1001350, P=1001350, Q=1001350, R=1001350, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[253] A="Total costs (if successful) discounted"
    B  =B248 + B251   <- as written in B253  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:AF  =C248*(1-$B$127)^(C$243-1) + C251*(1-$B$157)^(C$243-1)   <- as written in C253  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=274270, D=473798.4, E=656925.696, F=758289.5309, G=850493.1779, H=816473.4507, I=783814.5127, J=752461.9322, K=722363.4549, L=693468.9167, M=665730.1601, N=639100.9536, O=613536.9155, P=588995.4389, Q=565435.6213, R=542818.1965, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
    AG  =AG248/$B$127*(1-$B$127)^(AG$243-1) + AG251/$B$127*(1-$B$157)^(AG$243-1)   <- as written in AG253  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AG=0
[254] A="NPV total costs, if charity successful"
    B  =SUM(B253:AG253)   <- as written in B254  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=10397976.36
    C  =IF(ROUND(B254,0)=ROUND(B186,0),"$","ERROR please check formulas are corect")   <- as written in C254  (pattern 2 of 2 in this row)
        values: C=$
[256] A="Total fixed costs (if unsuccessful)"
    B:AC  =IF(B243>$B$106,0,B248)   <- as written in B256  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=280000, F=280000, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[257] A="Total variable costs (if unsuccessful)"
    B:AC  =IF(B$243>$B$106,0,$B$107*B251)   <- as written in B257  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[258] A="Total costs (if unsuccessful)"
    B:AG  =SUM(B256:B257)   <- as written in B258  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=280000, F=280000, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[259] A="Total costs (if unsuccessful) disocunted"
    B:AF  =B256*(1-$B$127)^(B$243-1) + B257*(1-$B$157)^(B$243-1)   <- as written in B259  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=130000, D=196800, E=258048, F=247726.08, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
    AG  =AG256/$B$127*(1-$B$127)^(AG$243-1) + AG257/$B$157*(1-$B$157)^(AG$243-1)   <- as written in AG259  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AG=0
[260] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B259:AC259)   <- as written in B260  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=832574.08
    C  =IF(ROUND(B260,0)=ROUND(B187,0),"$","ERROR please check formulas are corect")   <- as written in C260  (pattern 2 of 2 in this row)
        values: C=$
[262] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:AG  =IF(C$243=$B$160,$B$164,IF(C$243>$B$160,IF($B$162>=C$243,B262+$B$168,0),0))   <- as written in C262  fmt #,##0
        values: C=6325.280289, D=12650.56058, E=18975.84087, F=25301.12115, G=31626.40144, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[263] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:AG  =IF(C$243>=$B$173,IF(C$243<=$B$174,$B$177,0),0)   <- as written in C263
        values: C=0, D=0, E=0, F=0, G=0, H=31626.40144, I=31626.40144, J=31626.40144, K=31626.40144, L=31626.40144, M=31626.40144, N=31626.40144, O=31626.40144, P=31626.40144, Q=31626.40144, R=31626.40144, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[264] A="Total impact"
    B:AG  =SUM(B262:B263)   <- as written in B264
        values: B=0, C=6325.280289, D=12650.56058, E=18975.84087, F=25301.12115, G=31626.40144, H=31626.40144, I=31626.40144, J=31626.40144, K=31626.40144, L=31626.40144, M=31626.40144, N=31626.40144, O=31626.40144, P=31626.40144, Q=31626.40144, R=31626.40144, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[265] A="Total impact, discounted"
    B  entered values: B=0
    C:AF  =C264*(1-$B$158)^(C$243-1)   <- as written in C265  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=6325.280289, D=11499.35956, E=15679.37677, F=19003.40464, G=21592.61852, H=19627.69024, I=17841.57043, J=16217.98752, K=14742.15065, L=13400.61494, M=12181.15898, N=11072.67352, O=10065.06023, P=9149.139746, Q=8316.568029, R=7559.760338, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
    AG  =AG264/$B$158*(1-$B$158)^(AG$243-1)   <- as written in AG265  (pattern 2 of 2 in this row)  fmt #,##0
        values: AG=0
[266] A="Total impact, NPV"
    B  =SUM(B265:AC265)   <- as written in B266  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=214274.4144
    C  =IF(ROUND(B266,0)=ROUND(B192,0),$B$6,"ERROR please check formulas are corect")   <- as written in C266  (pattern 2 of 2 in this row)
        values: C=[DALY]
[269] A="Result 3 – cost effectiveness, assume sucess"
[270] A="R3: Total reach of charity, assume success (not discounted)"
    B  =SUM(B$251:AC$251)/B$31   <- as written in B270  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=176400
    C  =$B$5&" reached"   <- as written in C270  (pattern 2 of 2 in this row)
        values: C=[person] reached
[271] A="R3: Total cost, assume success" | C="$"
    B  =B$254   <- as written in B271  fmt [$$]#,##0
        values: B=10397976.36
[272] A="R3: Total impact, assume success"
    B  =B$266   <- as written in B272  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=214274.4144
    C  =$B$6   <- as written in C272  (pattern 2 of 2 in this row)
        values: C=[DALY]
[273] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B271/B272   <- as written in B273  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=48.5264486
    C  ="$/"&$B$6   <- as written in C273  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[274] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =1000*(1/B273)   <- as written in B274  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=20.60731887
    C  =$B$6&"/$1000"   <- as written in C274  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[277] A="** Result 4 – cost effectiveness FINAL RESULT **"
[278] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$254+((1-B$105)/B$105)*B$260   <- as written in B278  fmt [$$]#,##0
        values: B=10754793.82
[279] A="R4: Total impact"
    B  =B$266   <- as written in B279  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=214274.4144
    C  =$B$6   <- as written in C279  (pattern 2 of 2 in this row)
        values: C=[DALY]
[280] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B278/B279   <- as written in B280  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=50.19168458
    C  ="$/"&$B$6   <- as written in C280  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[281] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =1000*(1/B280)   <- as written in B281  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=19.92361899
    C  =$B$6&"/$1000"   <- as written in C281  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[284] A="Result 5 – cost effectiveness, inc. costs to government and other actors"
[285] A="DISBENEFITS MODEL (Preferred)"
[286] A="R5: Total cost (per successful charity)" | C="$"
    B  =B278   <- as written in B286  fmt [$$]#,##0
        values: B=10754793.82
[287] A="R5: Total impact, inc benefits/disbenefits of gov costs etc"
    B  =B279+B$235   <- as written in B287  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C287  (pattern 2 of 2 in this row)
        values: C=[DALY]
[288] A="R5: Cost effectiveness per year ($/Impact)"
    B  =B286/B287   <- as written in B288  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C288  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[289] A="R5: Cost effectiveness per year (Impact/$1000)"
    B  =1000*(1/B288)   <- as written in B289  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C289  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[291] A="NEGATIVE COSTS MODEL (Alternative)"
[292] A="R6: Total cost, inc gov costs (reduced)" | C="$"
    B  =B278+B199*B227   <- as written in B292  fmt [$$]#,##0
        values: B=10754793.82
[293] A="R6: Total impact"
    B  =B279   <- as written in B293  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=214274.4144
    C  =$B$6   <- as written in C293  (pattern 2 of 2 in this row)
        values: C=[DALY]
[294] A="R6: Cost effectiveness per year ($/Impact)"
    B  =B292/B293   <- as written in B294  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=50.19168458
    C  ="$/"&$B$6   <- as written in C294  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[295] A="R6: Cost effectiveness per year (Impact/$1000)"
    B  =1000*(1/B294)   <- as written in B295  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=19.92361899
    C  =$B$6&"/$1000"   <- as written in C295  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
```
