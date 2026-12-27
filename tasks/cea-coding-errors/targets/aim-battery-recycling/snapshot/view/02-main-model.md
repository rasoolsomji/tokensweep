# Main model

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source"
[2] A="Description of intervention"
[3] A="This is a policy/advocacy intervention that targets ULAB recycling in Thailand and scaling to two other similar countries. The goal would be the push some of the informal recycling market share into the formal recycling sector. We are moddeling some general policy improvements here, based on an estimate of the effect of BLL."
[4] A="Geographic focus:" [note] | B="Thailand"
[5] A="Beneficiary – this CEA models the costs effect and reach per:" | B="country"
[6] A="Impact – this CEA models the impact in terms of:" | B="DALY equivelents"
[9] A="Costs of intervention"
[11] A="1. FIXED COSTS"
[12] A="Fixed costs in first year" | C="$" | D="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k"
    B  entered values: B=130000  fmt [$$]#,##0
[13] A="Ongoing annual fixed costs when at scale - base" | C="$" | D="Based on estimate from Joey"
    B  entered values: B=280000  fmt [$$]#,##0
[14] A="Total ongoing annual fixed costs when at scale" | C="$"
    B  =B13   <- as written in B14  fmt [$$]#,##0
        values: B=280000
[16] A="2. VARIABLE CHARITY COSTS"
[17] C="$"
    A  ="Median salary in "&B4   <- as written in A17  (pattern 1 of 2 in this row)
        values: A=Median salary in Thailand
    B  =INDEX('Median salaries'!G:G,MATCH(B4,'Median salaries'!A:A,0))   <- as written in B17  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: B=14366.01944
[18] A="Policy costs" | C="$" | D="Policy costs: We use $50,000 + 5 * median local salary"
    B  =50000 + 5*B17   <- as written in B18  fmt [$$]#,##0
        values: B=121830.0972
[19] A="Cost per additional country" | C="$/country"
    B  =B18   <- as written in B19  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=121830.0972
    D  ="Unsure what those other countries are; assuming the same costs as "&B4   <- as written in D19  (pattern 2 of 2 in this row)
        values: D=Unsure what those other countries are; a…
[21] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[22] A="Total costs when at scale" | D="For display; not actually used in any formula"
    B  =B14 + B19*B103   <- as written in B22  fmt [$$]#,##0
        values: B=645490.2917
[24]
    A  ="Effects per "&$B$5   <- as written in A24
        values: A=Effects per country
[25] A="Key assumptions / data"
[26] A="One year of doubled consumption to DALYs [fixed]" | C="ratio"
    B  =1/2.5   <- as written in B26  fmt #,##0.000
        values: B=0.4
[27] A="Discount rate for health impacts" | C="% discounted"
    B  entered values: B=0.014  fmt 0.0%
[28] A="Discount rate for consumption impacts" | C="% discounted"
    B  entered values: B=0.04  fmt 0.0%
[29] A="Population per country" | C="people" | E="https://ourworldindata.org/grapher/population?time=latest&country=~THA&focus=~THA"
    B  entered values: B=71700000  fmt #,##0
[30] A="Births per country per year" | C="births" | E="https://ourworldindata.org/grapher/crude-birth-rate"
    B  =8.24/1000*B29   <- as written in B30  fmt #,##0
        values: B=590808
[32] A="Reduction in BLLs due to the intervention"
[33] A="Percentage of burden attributable to informal ULAB recycling"
[34] A="Directly due to ULAB recycling" | C="%" | D="Best guess based on tab on 'overall GBD ULAB recycling' and upcoming paper from Forsyth which states that ULABs are responsible for 30% of lead poisoning in Dhaka, Bangladesh. Bret Ericson thought it is somewhere around 10%, Hugo thought 20%."
    B  entered values: B=0.15  fmt 0%
[35] A="Total burden attributable to cookware" | C="%" | D="Best guess"
    B  entered values: B=0.25  fmt 0%
[36] A="% of cookware contamination resulting from ULAB recycling." | C="%" | D="Intuition. Some experts told us that in Mexico, both formal and informal recyclers sell lead (dust) to artisinal cookware makers."
    B  entered values: B=0.1  fmt 0%
[37] A="Additional contamination via grown crops near ULAB recycling plants/informal recyclers" | C="%" | D="One route is contamination via vegetables, see paper: https://www.sciencedirect.com/science/article/abs/pii/S0013935123012215"
    B  entered values: B=0.02  fmt 0%
[38] A="Percentage attributable to formal and informal ULAB recycling" | C="%"
    B  =B34 + B35*B36 + B37   <- as written in B38  fmt 0.0%
        values: B=0.195
[40] A="Decrease in burden when substantial regulations are implemented"
[41] A="Estimating the effect of the policies in Brazil" | D="We base our calculation on the effect estimated for Brazil"
[42] A="Burden due to informal recycling in Brazil before improved regulation" | C="%" | D="Estimate, based on assuming that the formal sector emits 5x less lead (per battery) than the informal sector, which seems plausible (see Table 1 in the report)"
    B  entered values: B=0.8  fmt 0%
[43] A="Size of informal sector in Brazil before improved regulation" | C="%" | D="Carlos Zaim mentioned 40-45% , other sources claim 'the majority', so i went for 45%. Also, the blogpost mention some rough numbers, but that must have come from Carlos as well- https://leadbatteries.substack.com/p/how-brazil-solved-its-lead-acid-battery"
    B  entered values: B=0.45  fmt 0%
[44] A="Size of informal sector in Brazil after regulation" | C="%" | D="IBER has 75% of market in 2022, could expect this to have increased"
    B  entered values: B=0.1  fmt 0%
[45] A="Decrease of size of informal recycling due to regulations" | C="%" | D="Mark stevenson made a judgementcall, that a decrease of 50% would happen if taxes are cut in India Hugo: This number should be at least 50%. Best info he got on this was a quote: "most was informal before", Now 75% of the battery recycling is going via IBER. Also, Pure Earth states about 80%, see here: https://www.google.com/url?q=https://e360.yale.edu/features/getting-the-lead-out-why-battery-rec…"
    B  =1-B44/B43   <- as written in B45  fmt 0%
        values: B=0.7777777778
[46] A="Decrease of total ULAB burden due to regulations" | C="%"
    B  =B42*B45   <- as written in B46  fmt 0%
        values: B=0.6222222222
[48] A="Discounts for moving to a new context"
[49] A="Improved policies not as effective as in Brazil, e.g. different response as there are different incentives, unknown" | C="% reduction" | D="Intuition, there might be many reasons to think that the policy is not as effective. We err on the side that things worked out quite well for Brazil, e.g. because only some of the policies may be implemented"
    B  entered values: B=0.35  fmt 0%
[50] A="Enforcement is not as good as in Brazil" | C="% reduction" | D="It seems like with IBER, things worked out very well in Brazil. This might not work out up to such an extent in Thailand"
    B  entered values: B=0.2  fmt 0%
[51] A="When informal recyclers are gone, site may still be contaminated (until cleaned)" | C="% reduction" | D="Impact comes from informal recyclers not relocating and no new informal recyclers starting. Carlos explained that as part of the Brazil legislation, one needs to clean up the plot before it can be used. Therefore, this is much a smaller problem. Updated the discount from 70% to 40%, as i expect this legislation not to be watertight, and potentially now viable to introduce in other countries."
    B  entered values: B=0.4  fmt 0%
[52] A="Decrease of total ULAB burden of a country when policies are improved substantially" | C="%"
    B  =B46*(1-B49)*(1-B50)*(1-B51)   <- as written in B52  fmt 0%
        values: B=0.1941333333
[54] A="Overall effect"
[55] A="Reduction in burden if substantial regulations are implemented" | C="% reduction"
    B  =B38*B52   <- as written in B55  fmt 0.0%
        values: B=0.037856
[57] A="Health effect (CVD and kidney disease)"
[58] A="DALY burden (GBD)"
[59] A="Total health burden in DALYs due to lead exposure (in 2021) in the country" | C="DALY/year" | D="Health burden of lead exposure in Thailand. Note that this only considers cardiovascular diseases and kidney diseases." | E="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2021-permalink/f35471a2acd6ed1a409c70b34c920728"
    B  entered values: B=121536  fmt #,##0
[60] A="Total DALY burden lead exposure due to ULAB recycling" | C="DALY/year" | D="Not used"
    B  =B59*B38   <- as written in B60  fmt #,##0
        values: B=23699.52
[61] A="Percentage of health burden that is locked in, in the year the intervention is rolled out" | C="%" | D="Lead accumulates in the body and causes damage to organs over time. Therefore, even when a source of exposure is removed, some of its health effects will persist (or be "locked in"). We expect that some percentage of the health benefits will materialize relatively quickly but some only be seen in a future generation. We have not been able to research this point in depth but, based on a conversatio…"
    B  entered values: B=0.5  fmt 0%
[62] A="Total DALY reduction due to the intervention, per country per year" | C="DALY/year" | D="Effect in year 1"
    B  =B59*B55*B61   <- as written in B62  fmt #,##0
        values: B=2300.433408
[64] A="Growth of effect over time" | D="We expect the health effect to grow over time, as sketched out in this section. However, for simplicity, this assumption is not integrated into the model."
[65] A="Effect size in the year the intervention is rolled out" | C="%"
    B  =B55*(1-B61)   <- as written in B65  fmt 0.0%
        values: B=0.018928
[66] A="Effect size once lock-in burden disappears" | C="% reduction"
    B  =B55   <- as written in B66  fmt 0.0%
        values: B=0.037856
[67] A="Number of years until locked-in effects disappear" | C="years" | D="We estimate that the effect size will linearly increase over the scope of 20 years."
    B  entered values: B=20
[68] C="%"
    A  ="Increase in effect size during the first "&B67&" years, per year"   <- as written in A68  (pattern 1 of 2 in this row)
        values: A=Increase in effect size during the first…
    B  =(B66-B65)/B67   <- as written in B68  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=0.0009464
[70] A="Cognitive and economic effects"
[71] A="BLL in Country" | C="µg/dL" | D="This is 2019, assuming nothing has changed. Note that Brazil was only 2.19 at the time." | E="https://ourworldindata.org/grapher/lead-concentrations-blood-children?tab=table"
    B  entered values: B=5.12  fmt 0.00
[72] A="Reduction in BLL thanks to policies introduced" | C="% change" | D="Assumed to be the same as the burden reduction"
    B  =B55   <- as written in B72  fmt 0.0%
        values: B=0.037856
[73] A="Intermediate effect size - reduction in BLL" | C="μg/dL"
    B  =B71*B72   <- as written in B73  fmt #,##0.00
        values: B=0.19382272
[74] A="Internal validity effect" [note] | C="% change" | D="Not used (this is relevant when effect size is taken from a study)"
    B  entered values: B=0  fmt 0%
[75] A="External validity effect" [note] | C="% change" | D="Not used"
    B  entered values: B=0  fmt 0%
[76] A="Discounted effect size - reduction in BLL" | C="μg/dL"
    B  =B73*(1+B74)*(1+B75)   <- as written in B76  fmt #,##0.00
        values: B=0.19382272
[77] A="Estimated IQ point loss per 1 μg/dl increase in blood levels throughout childhood" | C="IQ points per μg/dL" | D="There is substantial uncertainty about this relationship. A seminal study by Lanphear et al. (2005) estimates 0.5 IQ points per 1 μg/dL at BLLs below 10 μg/dL. This is also what the LEEP model uses (see link). However, modelers such as GiveWell have used a more conservative value of 0.20 with a 25% downward validity discount (resulting in 0.15). We have chosen to use the original 0.5 with the same…" | E="https://www.givewell.org/research/incubation-grants/Pure-Earth-lead-exposure-July-2021 https://docs.google.com/document/d/1NH99fuXpXcCcz-vjaP1x3ZOVDNYd4gflWWb2B5y3TcQ/edit#heading=h.cqwbetxdrmad https://my.causal.app/models/212624" | F="(note that this is higher than our previous model for lead research)"
    B  =0.5*0.75   <- as written in B77  fmt #,##0.00
        values: B=0.375
[78] A="IQ points gained per person" | C="IQ points"
    B  =B76*B77   <- as written in B78  fmt #,##0.000
        values: B=0.07268352
[79] A="% increase in income (/consumption) for every 1 point increase in IQ" | C="% change" | D="From GiveWell" | E="https://docs.google.com/spreadsheets/d/15h60n8jDSQMFpmA_y4ilYOUE0mP-C9SRosEMHuWDnug/edit#gid=154585324"
    B  entered values: B=0.0067  fmt 0.00%
[80] A="% increase in income per person (in each year of working life)" | C="% change"
    B  =B78*B79   <- as written in B80  fmt 0.000%
        values: B=0.000486979584
[81] A="Future fertility rate in a typical target country (a guess)" | D="A big guess. But most of the short-listed countries are richer LMCs or UMCs, which have quite low fertility rates"
    B  entered values: B=1.5  fmt 0.0
[82] A="Multiplier for resource sharing" | C="coefficient" | D="Each working adult's income benefits not only the worker but also dependents (e.g. children)"
    B  =(2+B81)/2   <- as written in B82  fmt 0.0
        values: B=1.75
[83] A="Conversion to consumption doublings" | C="ratio" | D="Assuming all extra income is consumed"
    B  =log(1+B80,2)*B82   <- as written in B83  fmt #,##0.00000
        values: B=0.001229186034
[84] A="DALY equivalents per person per year of their working life" | C="DEs/person/year" | D="DE = DALY equivalent"
    B  =B83*B26   <- as written in B84  fmt #,##0.00000
        values: B=0.0004916744136
[85] A="Number of years of working life" | C="years" | D="Length of working life"
    B  =65-20   <- as written in B85  fmt #,##0
        values: B=45
[86] A="Total DALY-equivalent benefit over working life" | C="DEs/person"
    B  =-PV(B28,B85,B84)   <- as written in B86  fmt #,##0.0000
        values: B=0.01018751337
[87] A="Delay in benefits" | C="years" | D="Age when people start working. (Note that this could probably be a bit less, as the damage doesn't just happen around birth but also in childhood)"
    B  entered values: B=15  fmt #,##0
[88] A="Present value of consumption benefit" | C="DEs/person"
    B  =B86*(1-B28)^B87   <- as written in B88  fmt #,##0.0000
        values: B=0.005522512243
[89] A="Total net impact per country per year" | C="DEs/country" | D="Impact is primarily associated with births"
    B  =B88*B30   <- as written in B89  fmt #,##0
        values: B=3262.744413
[91] A="Change of the effect over time" | D="We expect the cognitive effects will affect additional birth cohorts, as sketched out in this section. However, for simplicity, this assumption is not integrated into the model."
[92] A="Additional birth cohorts affected after" | D="Lead exposure affects brain development throughout childhood, not only at birth, which means that children already been born by the time of the intervention's roll-out will also partly benefit. We didn't have time to research this question in depth, but, based on an answer from ChatGPT, we estimate that ~50% of the brain damage happens by age 2 and ~80% by age 5. Summing over ages 1-10, we roughly…"
    B  entered values: B=2  fmt 0.0
[93] A="Effect in the first year after roll-out" | C="DEs/person"
    B  =B89*(1+B92)   <- as written in B93  fmt #,##0
        values: B=9788.23324
[95] A="Total impact per year"
[96] A="Total net impact, per country per year, at scale" | C="DEs/person"
    B  =B62+B89   <- as written in B96  fmt #,##0
        values: B=5563.177821
[98] A="% of effect that is due to health effects" | C="%" | D="This is significantly higher than LEEP's estimate of <20%. We are not fully sure what's driving this difference. One reason is that GBD's estimates of the health burden of lead exposure have increased (by ~50%); however, this alone is not enough to explain the difference."
    B  =B62/B96   <- as written in B98  fmt 0%
        values: B=0.4135106735
[100] A="Reach of intervention"
[102]
    A  ="Number of "&$B$5&"s can reach a year when at scale"   <- as written in A102
        values: A=Number of countrys can reach a year when…
[103] A="Number of countries worked in at scale" | C="count" | D="We estimate that the charity can work in three countries in parallel, though we are very uncertain about this"
    B  entered values: B=3  fmt #,##0
[105] A="Result 1 – cost effectiveness, at scale, assume success, ignoring counterfactuals"
[106] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals" | C="countries/year"
    B  =B103   <- as written in B106  fmt #,##0
        values: B=3
[107] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B  =B$22   <- as written in B107  fmt [$$]#,##0
        values: B=645490.2917
[108] A="R1: Impact per year, at scale, assume success, ignore counterfactuals" | C="DEs/year"
    B  =B96*B106   <- as written in B108  fmt #,##0
        values: B=16689.53346
[109] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)" | C="$/DE"
    B  =B107/B108   <- as written in B109  fmt [$$]#,##0
        values: B=38.67635324
[110] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)" | C="DEs/$1000"
    B  =1000*(1/B109)   <- as written in B110  fmt #,##0.0
        values: B=25.85559176
[112] A="% of costs that are fixed"
    B  =B13/B107   <- as written in B112  fmt 0.0%
        values: B=0.4337787936
[114] A="Tractability & counterfactuals"
[115] A="Probability of success etc"
[116] A="Probability of success [suggest: 90% for direct, 25% for policy]" [note] | C="%" | D="Best guess. For comparison, LEEP currently assumes very high chance of success per country (~80%+, from memory) but we think that this work is much less tractable. For lead research, we assumed 10%, since less of that overall ToC is under the charity's control."
    B  entered values: B=0.2  fmt 0%
[117] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years" | D="Seems reasonable, as timelines for progress might be quite long"
    B  entered values: B=4
[118] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note] | C="%"
    B  entered values: B=0.4  fmt 0%
[120] A="Counterfactuals"
[121] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="One would expect, now that there is the LEAF funding, that change might happen anyway. Via their awareness raising or via UN/UNEP/OP there would be a policy level change."
    B  entered values: B=0.04  fmt 0%
[122] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B121)),"never")   <- as written in B122  fmt 0.0
        values: B=16.97974802
[123] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B117&"yrs"   <- as written in A123  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B121)^B117   <- as written in B123  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.15065344
[124] C="%"
    A  =" In case useful: Total prob. change happens within "&B117&"yrs"   <- as written in A124  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B116)*(1-B121)^B117   <- as written in B124  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.320522752
[127] A="Result 2 – cost effectiveness, at scale"
[128] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =B$109/(B$116-B$116*B$123)   <- as written in B128  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=227.6829922
    C  ="$/"&$B$6   <- as written in C128  (pattern 2 of 2 in this row)
        values: C=$/DALY equivelents
[129] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B128)   <- as written in B129  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=4.392071583
    C  =$B$6&"/$1000"   <- as written in C129  (pattern 2 of 2 in this row)
        values: C=DALY equivelents/$1000
[132] A="Scale timing and discounting"
[134] A="Timing for costs"
[135] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted" | D="A weighted average of the two discount rates, given that there are both health and consumption benefits. Note that this will only generate an approximately correct result. It would have been preferable to model the health and consumption benefits separately, with separate discount rates."
    B  entered values: B=0.04  fmt 0.0%
[136] A="Period [1] – scaling costs"
[137] A="Cost period begins in year __ [fixed]" | C="Year" | D="Keeping the defaults"
    B  entered values: B=1  fmt #,##0
[138] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
    B  entered values: B=3  fmt #,##0
[139] A="Costs at period start" | C="$"
    B  =B$12   <- as written in B139  fmt [$$]#,##0
        values: B=130000
[140] A="Costs at period end" | C="$"
    B  =B$14   <- as written in B140  fmt [$$]#,##0
        values: B=280000
[141] A="Step1: Increase per year" | C="$"
    B  =(B140-B139)/(B138-B137)   <- as written in B141  fmt [$$]#,##0
        values: B=75000
[142] A="Step2: Total length of period" | C="years"
    B  =B138-B137+1   <- as written in B142  fmt #,##0.00
        values: B=3
[143] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$135)^B142   <- as written in B143  fmt 0.00%
        values: B=0.884736
[144] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B139*((1-B143)) + B141*((1-B143)/(B$135)-1-(B142-1)*B143)) /(B$135))   <- as written in B144  fmt [$$]#,##0
        values: B=584848
[145] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B144*(1-B$135)^(B137-1)   <- as written in B145  fmt [$$]#,##0
        values: B=584848
[146] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B139*((1-(1-B$135)^(B138-B137+1))) + ((B140-B139)/(B138-B137))*((1-(1-B$135)^(B138-B137+1))/(B$135)-1-((B138-B137+1)-1)*(1-B$135)^(B138-B137+1))) /(B$135)) *(1-B$135)^(B137-1)   <- as written in B146  fmt [$$]#,##0
        values: B=584848
[147] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$117<B137,0, IF(B$117>B138,B146, ((B139*((1-(1-B$135)^(B$117-B137+1))) + B141*((1-(1-B$135)^(B$117-B137+1))/(B$135)-1-((B$117-B137+1)-1)*(1-B$135)^(B$117-B137+1))) /(B$135)) *(1-B$135)^(B137-1) ))   <- as written in B147  fmt [$$]#,##0
        values: B=584848
[148] A="Period [2] – one-off costs" | D="No one-off costs have been modeled"
[149] A="Costs are spread out starting in year __" | C="Year"
    B  entered values: B=1
[150] A="Costs are spread out ending in year __" | C="Year"
    B  entered values: B=1
[151] A="Costs each year over period are"
    B  entered values: B=0  fmt [$$]#,##0
[152] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B150="ongoing", B151/B$135, B151*((1-(1-B$135)^B150))/(B$135)) - B151*((1-(1-B$135)^(B149-1)))/(B$135))   <- as written in B152  fmt [$$]#,##0
        values: B=0
[153] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$117<B149,0,IF(B$117>=B150,B152, ( #REF!*((1-(1-B$135)^B$117))/(B$135) - #REF!*((1-(1-B$135)^(B149-1)))/(B$135) )))   <- as written in B153  fmt [$$]#,##0
        values: B=0
[154] A="Period [3] – ongoing costs"
[155] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
    B  =B$138+1   <- as written in B155  fmt #,##0
        values: B=4
[156] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year"
    B  entered values: B=6
[157] A="Costs each year over period are"
    B  =B$14   <- as written in B157  fmt [$$]#,##0
        values: B=280000
[158] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B156="ongoing", B157/B$135, B157*((1-(1-B$135)^B156))/(B$135)) - B157*((1-(1-B$135)^(B155-1)))/(B$135))   <- as written in B158  fmt [$$]#,##0
        values: B=713847.4721
[159] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$117<B155,0,IF(B$117>=B156,B158, ( B157*((1-(1-B$135)^B$117))/(B$135) - B157*((1-(1-B$135)^(B155-1)))/(B$135) )))   <- as written in B159  fmt [$$]#,##0
        values: B=247726.08
[161] A="Timing for impacts and variable costs"
[162] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%" | D="Thailand has a neglegible population growth rate" | E="https://www.worldometers.info/world-population/thailand-population/"
    B  entered values: B=0  fmt 0%
[163] A="DALY rate change over time - average expected market growth" | C="%" | D="Expected market growth, stay on the conservative side. This might halt (make an S-curve) after 10 years. If we go for longer periode than 16 years, then potentially go with 2% here."
    B  entered values: B=0.03  fmt 0%
[164] A="Effective discount rate, for costs over time" [note]
    B  =B$135   <- as written in B164  fmt 0.0%
        values: B=0.04
[165] A="Effective discount rate, for impacts over time, <10 years" | D="A weighted average of the health and consumption discount rates, given that there are both health and consumption benefits. Note that this will only generate an approximately correct result. It would have been preferable to model the health and consumption benefits separately, with separate discount rates. ... To this, we add the counterfactuals and the growth rate of the problem. To be conservati…"
    B  =AVERAGE.WEIGHTED(B27,B62,B28,B96) + B$121 - (B162+B163)   <- Google-only formula recovered from the export wrapper, as in B165; the stored result is all the export keeps  fmt 0.0%
        values: B=0.04239391841
[166] A="Effective discount rate, for impacts over time, 10+ years"
    B  =AVERAGE.WEIGHTED(B27,B62,B28,B96) + B$121 - (B162)   <- Google-only formula recovered from the export wrapper, as in B166; the stored result is all the export keeps  fmt 0.0%
        values: B=0.07239391841
[167] A="Effective discount rate, for health impacts over time" | D="not currently used (as I'm putting economic and health effects together, for simplicity)"
    B  =B$27+B$121-(B162+B163)   <- as written in B167  fmt 0.0%
        values: B=0.024
[168] A="Period [1] – initial scaling [scale increases each year]"
[169] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="year"
    B  entered values: B=3  fmt #,##0
[170] A="Number of countries reached in first year of period 1 [suggest: 0]" [note] | C="countries"
    B  entered values: B=1  fmt #,##0
[171] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="year"
    B  =B169+3   <- as written in B171  fmt #,##0
        values: B=6
[172] A="Cost in first year of period" | C="$"
    B  =B19*B170   <- as written in B172  fmt [$$]#,##0
        values: B=121830.0972
[173] A="Impact in frist year of period" | C="DALYs"
    B  =B$96*B170   <- as written in B173  fmt #,##0
        values: B=5563.177821
[174] A="Number of countries reached per year when at scale"
    B  =B$103   <- as written in B174  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3
    C  =$B$5&"/year"   <- as written in C174  (pattern 2 of 2 in this row)
        values: C=country/year
[175] A="Additional countries reached each year when scaling"
    B  =(B174-B170)/(B171-B169)   <- as written in B175  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.6666666667
    C  =$B$5&"/year"   <- as written in C175  (pattern 2 of 2 in this row)
        values: C=country/year
[176] A="Additional cost each year when scaling" | C="$/year"
    B  =B19*B175   <- as written in B176  fmt [$$]#,##0
        values: B=81220.06481
[177] A="Additional impact each year when scaling"
    B  =B$96*B175   <- as written in B177  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3708.785214
    C  =$B$6&"/year"   <- as written in C177  (pattern 2 of 2 in this row)
        values: C=DALY equivelents/year
[178] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B172*((1-(1-B$164)^(B171-B169+1))) + B176*((1-(1-B$164)^(B171-B169+1))/(B$164)-1-((B171-B169+1)-1)*(1-B$164)^(B171-B169+1))) /(B$164)) *(1-B$164)^(B169-1)   <- as written in B178  fmt [$$]#,##0
        values: B=831379.1501
[179] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B118* IF(B$117<B169,0, IF(B$117>B171,B178, ((B$19*B170*((1-(1-B$164)^(B$117-B169+1))) + B176*((1-(1-B$164)^(B$117-B169+1))/(B$164)-1-((B$117-B169+1)-1)*(1-B$164)^(B$117-B169+1))) /(B$164)) *(1-B$164)^(B169-1) ))   <- as written in B179  fmt [$$]#,##0
        values: B=116769.7623
[180] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B173*((1-(1-B$165)^(B171-B169+1))) + B177*((1-(1-B$165)^(B171-B169+1))/(B$165)-1-((B171-B169+1)-1)*(1-B$165)^(B171-B169+1))) /(B$165)) *(1-B$165)^(B169-1)   <- as written in B180  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=37598.46546
    C  =$B$6   <- as written in C180  (pattern 2 of 2 in this row)
        values: C=DALY equivelents
[181] A="Period [2] – running at scale [scale is now constant each year]"
[182] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
    B  =B$171+1   <- as written in B182  fmt #,##0
        values: B=7
[183] A="Impact period ends on year ___ OR "ongoing"" | B="ongoing" | C="Year"
[184] A="Annual number of countries reached"
    B  =B$103   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3
    C  =$B$5&"/year"   <- as written in C184  (pattern 2 of 2 in this row)
        values: C=country/year
[185] A="Annual cost" | C="$/year"
    B  =B19*B184   <- as written in B185  fmt [$$]#,##0
        values: B=365490.2917
[186] A="Annual impact"
    B  =B$96*B184   <- as written in B186  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16689.53346
    C  =$B$6&"/year"   <- as written in C186  (pattern 2 of 2 in this row)
        values: C=DALY equivelents/year
[187] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B156="ongoing", B185/B$164, B185*((1-(1-B$164)^B156))/(B$164)) - B185*((1-(1-B$164)^(B182-1)))/(B$164))   <- as written in B187  fmt [$$]#,##0
        values: B=0
[188] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$118* IF(B$117<B182,0,IF(B$117>=B183,B187, ( B185*((1-(1-B$164)^B$117))/(B$164) - B185*((1-(1-B$164)^(B182-1)))/(B$164) ) ))   <- as written in B188  fmt [$$]#,##0
        values: B=0
[189] A="NPV of impact over period [assumes steady]"
    B  =(IF(B183="ongoing", B186/B$165, B186*((1-(1-B$165)^B183))/(B$165)) - B186*((1-(1-B$165)^(B182-1)))/(B$165))   <- as written in B189  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=303572.2086
    C  =$B$6   <- as written in C189  (pattern 2 of 2 in this row)
        values: C=DALY equivelents
[190] A="Total vairable costs"
[191] A="Total NPV of variable costs over period"
    B  =B$178+B$187   <- as written in B191  fmt [$$]#,##0
        values: B=831379.1501
[194] A="Total discounted costs accounting for chance of success"
[195] A="NPV total costs, if charity successful" | C="$"
    B  =B$146+B$152+B$158+B$178+B$187   <- as written in B195  fmt [$$]#,##0
        values: B=2130074.622
[196] A="NPV total costs, if charity not successful" | C="$"
    B  =B$147+B$153+B$159+B$179+B$188   <- as written in B196  fmt [$$]#,##0
        values: B=949343.8423
[197] A="Total expected cost per successful charity" | C="$"
    B  =B195+((1-B$116)/B$116)*B196   <- as written in B197  fmt [$$]#,##0
        values: B=5927449.991
[199] A="Total discounted costs and impact over time"
[200] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B197   <- as written in B200  fmt #,##0
        values: B=5927449.991
[201] A="Total impact, NPV"
    B  =B$180+B$189   <- as written in B201  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=341170.674
    C  =$B$6   <- as written in C201  (pattern 2 of 2 in this row)
        values: C=DALY equivelents
[203] A="[OPTIONAL] Costs/savings to governments and other charities"
[205] A="1. KEY ASSUMPTIONS" [note]
[206] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[207] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[208] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[209] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[211] A="2. NON-CHARITY COSTS" [note]
[212] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[213] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[214] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$5&" per year"   <- as written in A214
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[216] A="3. NON-CHARITY COSTS TIMING"
[217] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[218] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B212*(1-B$135)^(B217-1)   <- as written in B218  fmt [$$]#,##0
        values: B=0
[219] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[220] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B183   <- as written in B220  fmt #,##0
        values: B=ongoing
[221] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B220="ongoing", B213/B$135, B213*((1-(1-B$135)^B220))/(B$135)) - B213*((1-(1-B$135)^(B219-1)))/(B$135))   <- as written in B221  fmt [$$]#,##0
        values: B=0
[222] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$5&" per year"   <- as written in A222
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[223] A="Total variable costs (discounted)" [note] | C="$"
    B  =B214/#REF!*B$191*(1-B$164)^B222   <- as written in B223  fmt [$$]#,##0
        values: B=#REF!
[224] A="Total non-charity costs"
    B  =B223+B221+B218   <- as written in B224  fmt [$$]#,##0
        values: B=#REF!
[226] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[227] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B118/2   <- as written in B227  fmt 0%
        values: B=0.2
[228] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B227*B224   <- as written in B228  fmt [$$]#,##0
        values: B=#REF!
[229] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B224+((1-B$116)/B$116)*B228   <- as written in B229  fmt [$$]#,##0
        values: B=#REF!
[231] A="5. RESULTS"
[232] A="Average consumption in country/location" | C="$"
    B  =(B208*(10^9)*B209)/(B207*(10^6))   <- as written in B232  fmt [$$]#,##0
        values: B=#DIV/0!
[233] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B224*B206/(B207*(10^6))   <- as written in B233  fmt [$$]#,##0.00
        values: B=#REF!
[234] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B233/B232))/ln(2)   <- as written in B234  fmt 0.00000
        values: B=#REF!
[235] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B234*(B207*10^6)   <- as written in B235  fmt 0
        values: B=#REF!
[236] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B235*B$26   <- as written in B236  fmt 0
        values: B=#REF!
[237]
    A  =$B$6&" total cost/benefit"   <- as written in A237  (pattern 1 of 3 in this row)
        values: A=DALY equivelents total cost/benefit
    B  =IF(C237="[DALY]",B236,IF(C237="[Consumption doublings]",B235,"please fill"))   <- as written in B237  (pattern 2 of 3 in this row)  fmt 0
        values: B=please fill
    C  =$B$6   <- as written in C237  (pattern 3 of 3 in this row)
        values: C=DALY equivelents
[240] A="Timeline check"
[241] A="Year"
    B:AF  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, I=7, J=8, K=9, L=10, M=11, N=12, O=13, P=14, Q=15, R=16, S=17, T=18, U=19, V=20, W=21, X=22, Y=23, Z=24, AA=25, AB=26, AC=27, AD=28, AE=29, AF=30
    AG  entered values: AG=31  fmt ##" +"
[243] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:AF  =IF(C$241=$B$137,$B$139,IF(C$241>$B$137,IF($B$138>=C$241,B243+$B$141,0),0))   <- as written in C243  fmt [$$]#,##0
        values: C=130000, D=205000, E=280000, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[244] A="Fixed costs: Period [2] – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:AF  =IF(C$241>=$B$149,IF(C$241<=$B$150,$B$151,0),0)   <- as written in C244  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[245] A="Fixed costs: Period [3] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:AF  =IF(C$241>=$B$155,IF(C$241<=$B$156,$B$157,0),0)   <- as written in C245  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=280000, G=280000, H=280000, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[246] A="Total fixed costs"
    B:AF  =SUM(B243:B245)   <- as written in B246  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=280000, F=280000, G=280000, H=280000, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[247] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:AF  =IF(C$241=$B$169,$B$172,IF(C$241>$B$169,IF($B$171>=C$241,B247+$B$176,0),0))   <- as written in C247  fmt [$$]#,##0
        values: C=0, D=0, E=121830.0972, F=203050.162, G=284270.2268, H=365490.2917, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[248] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:D  =IF(C$241>=$B$182,IF(C$241<=$B$183,$B$185,0),0)   <- as written in C248  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: C=0, D=0
    E:AF  =IF(E$241>=$B$182,IF(E$241<=$B$156,$B$185,0),0)   <- as written in E248  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[249] A="Total Variable costs"
    B:AF  =SUM(B247:B248)   <- as written in B249  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=121830.0972, F=203050.162, G=284270.2268, H=365490.2917, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[250] A="Total costs"
    B:AF  =B246+B249   <- as written in B250  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=401830.0972, F=483050.162, G=564270.2268, H=645490.2917, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[251] A="Total costs (if successful) discounted"
    B  =B246 + B249   <- as written in B251  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0
    C:AF  =C246*(1-$B$135)^(C$241-1) + C249*(1-$B$164)^(C$241-1)   <- as written in C251  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: C=130000, D=196800, E=370326.6176, F=427371.8682, G=479260.9761, H=526315.1604, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[252] A="NPV total costs, if charity successful"
    B  =SUM(B251:AC251)   <- as written in B252  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=2130074.622
    C  =IF(ROUND(B252,0)=ROUND(B195,0),"$","ERROR please check formulas are corect")   <- as written in C252  (pattern 2 of 2 in this row)
        values: C=$
[254] A="Total fixed costs (if unsuccessful)"
    B:AF  =IF(B241>$B$117,0,B246)   <- as written in B254  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=280000, F=280000, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[255] A="Total variable costs (if unsuccessful)"
    B:AF  =IF(B$241>$B$117,0,$B$118*B249)   <- as written in B255  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=48732.03889, F=81220.06481, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[256] A="Total costs (if unsuccessful)"
    B:AF  =SUM(B254:B255)   <- as written in B256  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=328732.0389, F=361220.0648, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[257] A="Total costs (if unsuccessful) disocunted"
    B:AF  =B254*(1-$B$135)^(B$241-1) + B255*(1-$B$164)^(B$241-1)   <- as written in B257  fmt [$$]#,##0
        values: B=0, C=130000, D=196800, E=302959.447, F=319584.3953, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0
[258] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B257:AC257)   <- as written in B258  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=949343.8423
    C  =IF(ROUND(B258,0)=ROUND(B196,0),"$","ERROR please check formulas are corect")   <- as written in C258  (pattern 2 of 2 in this row)
        values: C=$
[260] A="Countries: Period [1] – initial scaling"
    B  entered values: B=0
    C:AG  =IF(C$241=$B$169,$B$170,IF(C$241>$B$169,IF($B$171>=C$241,B260+$B$175,0),0))   <- as written in C260  fmt #,##0
        values: C=0, D=0, E=1, F=1.666666667, G=2.333333333, H=3, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[261] A="Countries: Period [2] – running at scale"
    B  entered values: B=0
    C:AG  =IF(C$241>=$B$182,IF(C$241="ongoing",$B$184,IF(C$241<=$B$183,$B$184,0)),0)   <- as written in C261  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=3, J=3, K=3, L=3, M=3, N=3, O=3, P=3, Q=3, R=3, S=3, T=3, U=3, V=3, W=3, X=3, Y=3, Z=3, AA=3, AB=3, AC=3, AD=3, AE=3, AF=3, AG=3
[262] A="Total countries"
    B:AG  =B260+B261   <- as written in B262
        values: B=0, C=0, D=0, E=1, F=1.666666667, G=2.333333333, H=3, I=3, J=3, K=3, L=3, M=3, N=3, O=3, P=3, Q=3, R=3, S=3, T=3, U=3, V=3, W=3, X=3, Y=3, Z=3, AA=3, AB=3, AC=3, AD=3, AE=3, AF=3, AG=3
[263] A="Impact: Period [1] – initial scaling"
    B:AG  =IF(B$241=$B$169,$B$170*$B$96,IF(B$241>$B$169,IF($B$171>=B$241,($B$170+(B241-$B$169)*$B$175)*$B$96,0),0))   <- as written in B263  fmt #,##0
        values: B=0, C=0, D=0, E=5563.177821, F=9271.963036, G=12980.74825, H=16689.53346, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
[264] A="Impact: Period [2] – running at scale"
    B  entered values: B=0  fmt #,##0
    C:AG  =IF(C$241>=$B$182,IF(C$241<=$B$183,$B$186,0),0)   <- as written in C264  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=16689.53346, J=16689.53346, K=16689.53346, L=16689.53346, M=16689.53346, N=16689.53346, O=16689.53346, P=16689.53346, Q=16689.53346, R=16689.53346, S=16689.53346, T=16689.53346, U=16689.53346, V=16689.53346, W=16689.53346, X=16689.53346, Y=16689.53346, Z=16689.53346, AA=16689.53346, AB=16689.53346, AC=16689.53346, AD=16689.53346, AE=16689.53346, AF=16689.53346, AG=16689.53346
[265] A="Intermediate impact"
    B:AG  =SUM(B263:B264)   <- as written in B265  fmt #,##0
        values: B=0, C=0, D=0, E=5563.177821, F=9271.963036, G=12980.74825, H=16689.53346, I=16689.53346, J=16689.53346, K=16689.53346, L=16689.53346, M=16689.53346, N=16689.53346, O=16689.53346, P=16689.53346, Q=16689.53346, R=16689.53346, S=16689.53346, T=16689.53346, U=16689.53346, V=16689.53346, W=16689.53346, X=16689.53346, Y=16689.53346, Z=16689.53346, AA=16689.53346, AB=16689.53346, AC=16689.53346, AD=16689.53346, AE=16689.53346, AF=16689.53346, AG=16689.53346
[266] A="Intermediate impact, discounted"
    B  entered values: B=0
    C:L  =C265*(1-$B$165)^(C$241-1)   <- as written in C266  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=0, D=0, E=5101.486398, F=8142.024, G=10915.59238, H=13439.36269, I=12869.61544, J=12324.02201, K=11801.55843, L=11301.24413
    M:AF  =M265*(1-$B$165)^10*(1-$B$166)^(M$241-11)   <- as written in M266  (pattern 2 of 3 in this row)  fmt #,##0
        values: M=10822.1401, N=10038.68298, O=9311.94338, P=8637.815311, Q=8012.490014, R=7432.434466, S=6894.371411, T=6395.26085, U=5932.282858, V=5502.821656, W=5104.450834, X=4734.919637, Y=4392.140251, Z=4074.176008, AA=3779.230443, AB=3505.637142, AC=3251.850333, AD=3016.436146, AE=2798.064513, AF=2595.501659
    AG  =(AG265/B$166)*(1-$B$165)^10*(1-$B$166)^(AF$241-11)   <- as written in AG266  (pattern 3 of 3 in this row)  fmt #,##0
        values: AG=35852.48204
[267] A="Total impact, NPV"
    B  =SUM(B266:AK266)   <- as written in B267  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=237980.0375
    C  =IF(ROUND(B267,0)=ROUND(B201,0),$B$6,"ERROR please check formulas are corect")   <- as written in C267  (pattern 2 of 2 in this row)
        values: C=ERROR please check formulas are corect
[270] A="Results"
[273] A="Result 3 – cost effectiveness, assume sucess"
[274] A="R3: Total cost, assume success" | C="$"
    B  =B$252   <- as written in B274  fmt [$$]#,##0
        values: B=2130074.622
[275] A="R3: Total impact, assume success"
    B  =B$267   <- as written in B275  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=237980.0375
    C  =$B$6   <- as written in C275  (pattern 2 of 2 in this row)
        values: C=DALY equivelents
[276] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B274/B275   <- as written in B276  (pattern 1 of 2 in this row)  fmt [$$]#,##0.0
        values: B=8.950644115
    C  ="$/"&$B$6   <- as written in C276  (pattern 2 of 2 in this row)
        values: C=$/DALY equivelents
[277] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =1000*(1/B276)   <- as written in B277  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=111.723803
    C  =$B$6&"/$1000"   <- as written in C277  (pattern 2 of 2 in this row)
        values: C=DALY equivelents/$1000
[280] A="** Result 4 – cost effectiveness FINAL RESULT **"
[281] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$252+((1-B$116)/B$116)*B$258   <- as written in B281  fmt [$$]#,##0
        values: B=5927449.991
[282] A="R4: Total impact"
    B  =B$267   <- as written in B282  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=237980.0375
    C  =$B$6   <- as written in C282  (pattern 2 of 2 in this row)
        values: C=DALY equivelents
[283] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B281/B282   <- as written in B283  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=24.90734119
    C  ="$/"&$B$6   <- as written in C283  (pattern 2 of 2 in this row)
        values: C=$/DALY equivelents
[284] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =1000*(1/B283)   <- as written in B284  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=40.14880562
    C  =$B$6&"/$1000"   <- as written in C284  (pattern 2 of 2 in this row)
        values: C=DALY equivelents/$1000
[285] A="R4: Cost effectiveness per year ($/Impact)" | C="$/consumption doubling"
    B  =B283/2.5   <- as written in B285  fmt [$$]#,##0
        values: B=9.962936478
[286] A="R4: Cost effectiveness per year (Impact/$1000)" | C="consumption doublings/$"
    B  =1000/B285   <- as written in B286  fmt #,##0
        values: B=100.372014
[287] A="Result 5 – cost effectiveness, inc. costs to government and other actors"
[288] A="DISBENEFITS MODEL (Preferred)"
[289] A="R5: Total cost (per successful charity)" | C="$"
    B  =B281   <- as written in B289  fmt [$$]#,##0
        values: B=5927449.991
[290] A="R5: Total impact, inc benefits/disbenefits of gov costs etc"
    B  =B282+B$237   <- as written in B290  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#VALUE!
    C  =$B$6   <- as written in C290  (pattern 2 of 2 in this row)
        values: C=DALY equivelents
[291] A="R5: Cost effectiveness per year ($/Impact)"
    B  =B289/B290   <- as written in B291  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#VALUE!
    C  ="$/"&$B$6   <- as written in C291  (pattern 2 of 2 in this row)
        values: C=$/DALY equivelents
[292] A="R5: Cost effectiveness per year (Impact/$1000)"
    B  =1000*(1/B291)   <- as written in B292  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#VALUE!
    C  =$B$6&"/$1000"   <- as written in C292  (pattern 2 of 2 in this row)
        values: C=DALY equivelents/$1000
[294] A="NEGATIVE COSTS MODEL (Alternative)"
[295] A="R6: Total cost, inc gov costs (reduced)" | C="$"
    B  =B281+B206*B229   <- as written in B295  fmt [$$]#,##0
        values: B=#REF!
[296] A="R6: Total impact"
    B  =B282   <- as written in B296  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=237980.0375
    C  =$B$6   <- as written in C296  (pattern 2 of 2 in this row)
        values: C=DALY equivelents
[297] A="R6: Cost effectiveness per year ($/Impact)"
    B  =B295/B296   <- as written in B297  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#REF!
    C  ="$/"&$B$6   <- as written in C297  (pattern 2 of 2 in this row)
        values: C=$/DALY equivelents
[298] A="R6: Cost effectiveness per year (Impact/$1000)"
    B  =1000*(1/B297)   <- as written in B298  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#REF!
    C  =$B$6&"/$1000"   <- as written in C298  (pattern 2 of 2 in this row)
        values: C=DALY equivelents/$1000
```
