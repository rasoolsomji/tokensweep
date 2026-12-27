# old in person PR CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Expected" | C="UseCarlo" | D="p05" | E="p95" | F="Param1" | G="Param2" | H="Param3" | I="NO EDIT" | J="Units" | K="Distr. mean" | L="Distr. median" | N="Description" | O="Source" | P="Comments" | Q="Replies"
    A  =IFERROR(IF(K4*L4*SUM(I3:I)+COUNTA(I3:I)=0,"Inputs",1/0),"YOU HAVE EDITED ROWS J K or L – PLEASE DO NOT DO THIS")   <- as written in A1
        values: A=Inputs
[2] A="Description of intervention" | I="DO NOT EDIT COLUMN" | K="FORMULA DO NOT EDIT THIS COLUMN"
[3] A="Charity would advocate for national policy, hire program officers to educate and train hospital staff of the importance of PR, as well as provide manuals to be distributed to patients, Charity is also expected to pay to cover the costs of PR.. This is aimed to increase pulmonary rehabilitation uptake/referral at outpatients, targeted towards severe COPD patients who just had hospitalisation and ex…"
[4] A="Modelled for Nepal"
    K  =SWITCH(C4:C250, "Normal", (D4:D250+E4:E250)/2, "Lognormal", EXP((LN(D4:D250)+LN(E4:E250))/2 + ((LN(E4:E250)-(LN(D4:D250)+LN(E4:E250))/2)/1.645)^2/2), "Beta", F4:F250/(F4:F250+G4:G250), "", "", "output", "")   <- as written in K4  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=
    L  =SWITCH(C4:C250, "Normal", (D4:D250+E4:E250)/2, "Lognormal", EXP((LN(D4:D250)+LN(E4:E250))/2), "Beta", "Not Implemented", "", "", "output", "")   <- as written in L4  (pattern 2 of 2 in this row)  fmt 0.00
        values: L=
[7] A="Tractability & counterfactuals"
[8] A="Probability of success etc"
[9] A="Probability per year that change would happen anyway (even if no charity)" [note] | C="LogNormal" | J="%"
    B  entered values: B=0.01331329997  fmt 0.00%
    D:E  entered values: D=0.0001, E=0.05  fmt 0%
    K:L  entered values: K=0.01331329997, L=0.002236067977  fmt 0.00
    F:I  EMPTY (no value, no formula)
[10] A="In case useful: Number yrs until 50%+ change happens anyway"
    B  =IFERROR(LOG(0.5,(1-B9)),"never")   <- as written in B10  fmt 0.0
        values: B=51.71691745
[11] A="Probability of success (that the expected impact happens) [suggest: 90% for direct, 30% for policy]" | C="Normal" | J="%"
    B,D:E  entered values: B=0.9, D=0.85, E=0.95  fmt 0%
    K:L  entered values: K=0.9, L=0.9  fmt 0.00
    F:I  EMPTY (no value, no formula)
[12] A="Last year charity runs if unsuccessful [suggest: 4]" | C="Normal" | J="years"
    B,D:E  entered values: B=4, D=1, E=6
    K:L  entered values: K=3.5, L=3.5  fmt 0.00
    F:I  EMPTY (no value, no formula)
[13]
    A  =" In case useful: Total prob. change happens in timeframe ("&B12&"yrs)"   <- as written in A13  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B11)*(1-B9)^B12   <- as written in B13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.9052199144
[16] A="Costs"
[17] A="Key assumptions"
[18] A="Discount rate, for costs [keep fixed in all CEAs]" | J="%"
    B  entered values: B=0.04  fmt 0.0%
[20] A="1. FIXED CHARITY COSTS"
[21] A="Period 1 – initial scaling" | N="This section assumes a linear increase in fixed costs during the scaling period"
[22] A="Cost period 1 begins in year __ [fixed]" | J="Year"
    B  entered values: B=1  fmt #,##0
[23] A="Cost period 1 ends in year __ [suggest: 2-5; min: 2]" | C="Normal" | J="Year" | N="Period inclusive of this year"
    B,D:E  entered values: B=3, D=2, E=4  fmt #,##0
    K:L  entered values: K=3, L=3  fmt 0.00
    F:I  EMPTY (no value, no formula)
[24] A="Costs at period 1 start [fixed, based on CE grant sizes]" | C="LogNormal" | J="$" | N="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k" | O="-"
    B,D:E  entered values: B=130000, D=100000, E=170000  fmt [$$]#,##0
    K:L  entered values: K=132090.9587, L=130384.0481  fmt 0
    F:I  EMPTY (no value, no formula)
[25] A="Fixed cost at scale" | C="LogNormal"
    B,D:E  entered values: B=250000, D=150000, E=400000  fmt [$$]#,##0
    K:L  entered values: K=256079.77, L=244948.9743  fmt 0.00
    F:J  EMPTY (no value, no formula)
[26] A="Cost of program officer"
    B  =B53   <- as written in B26  fmt [$$]#,##0
        values: B=11503.62019
[27] A="Costs at period 1 end [default: $250,000]" | J="$" | N="250k is standard fixed costs, covers around 4 fulltime staff + cost of additional program managers in Nepal"
    B  =B25+B26   <- as written in B27  fmt [$$]#,##0
        values: B=261503.6202
[28] A="Total fixed costs over period 1, NPV" | J="$"
    B  =B32*(1-B$18)^(B22-1)   <- as written in B28  fmt [$$]#,##0
        values: B=558923.4741
[29] A="Increase per year" | J="$"
    B  =(B27-B24)/(B23-B22)   <- as written in B29  fmt [$$]#,##0
        values: B=65751.8101
[30] A="Total length of period" | J="years"
    B  =B23-B22+1   <- as written in B30  fmt #,##0.00
        values: B=3
[31] A="Cumulative discount multiplier over period" | J="%"
    B  =(1-B$18)^B30   <- as written in B31  fmt 0.00%
        values: B=0.884736
[32] A="Total fixed costs of period at starting year of period" | J="$" | N="Formula based on SUM (a+kb)r^k, where k is variable 0→year (C10) and a is base cost (C19) and b is annual addition (C14) and r is the discount rate (C5)"
    B  =((B24*((1-B31)) + B29*((1-B31)/(B$18)-1-(B30-1)*B31)) /(B$18))   <- as written in B32  fmt [$$]#,##0
        values: B=558923.4741
[33] A="Total fixed costs over period, NPV (single line formula version)" | J="$"
    B  =((B24*((1-(1-B$18)^(B23-B22+1))) + ((B27-B24)/(B23-B22))*((1-(1-B$18)^(B23-B22+1))/(B$18)-1-((B23-B22+1)-1)*(1-B$18)^(B23-B22+1))) /(B$18)) *(1-B$79)^(B22-1)   <- as written in B33  fmt [$$]#,##0
        values: B=558923.4741
[34] A="Total fixed costs over period 1, NPV, if not successful" | J="$"
    B  =IF(B$12<B22,0, IF(B$12>B23,B28, ((B24*((1-(1-B$18)^(B$12-B22+1))) + B29*((1-(1-B$18)^(B$12-B22+1))/(B$18)-1-((B$12-B22+1)-1)*(1-B$18)^(B$12-B22+1))) /(B$18)) *(1-B$18)^(B22-1) ))   <- as written in B34  fmt [$$]#,##0
        values: B=558923.4741
[35] A="Period 2 – ongoing costs" | B="← Can copy and paste these rows (or section above) to add additional costing periods below"
[36] A="Cost period 2 begins in year ___ [previous period end +1]" | J="Year"
    B  =B23+1   <- as written in B36  fmt #,##0
        values: B=4
[37] A="Cost period 2 ends on year ___ OR "ongoing" [suggest: 16]" | C="LogNormal" | J="Year"
    B,D:E  entered values: B=10, D=1, E=4
    K:L  entered values: K=2.185668785, L=2  fmt 0.00
    F:I  EMPTY (no value, no formula)
[38] A="Annual fixed costs in this period" | J="$" | O="-"
    B  =B27   <- as written in B38  fmt [$$]#,##0
        values: B=261503.6202
[39] A="Total fixed costs over period 2, NPV" | J="$"
    B  =(IF(B37="ongoing", B38/B$18, B38*((1-(1-B$18)^B37))/(B$18)) - B38*((1-(1-B$18)^(B36-1)))/(B$18)) *(1-B$18)^(B36-1)   <- as written in B39  fmt [$$]#,##0
        values: B=1271930.221
[40] A="Total fixed costs over period 2, NPV, if not successful" | J="$"
    B  =IF(B$12<B36,0,IF(B$12>B37,B39, B38*((1-(1-B$18)^B$12))/(B$18) - B38*((1-(1-B$18)^(B36-1)))/(B$18) )) *(1-B$18)^(B36-1)   <- as written in B40  fmt [$$]#,##0
        values: B=204693.9957
[42] A="Program officer costs"
[43] A="Average number of beds per Hospital" | J="No. of beds" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8935543/"
    B  =average(54,55)   <- as written in B43  fmt #,##0.00
        values: B=54.5
[44] A="Median length of stay in hospital" | J="days"
    B  entered values: B=5  fmt #,##0.00
[45] A="Patients per hospital per year" | N="According to this study, 124 patients were registered in two hospitals within the span of 46 days" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8935543/"
    B  =124/2*(46/365)*100   <- as written in B45  fmt #,##0.00
        values: B=781.369863
[46] A="Number of hospitals needed to serve all COPD hospitalisations"
    B  =B127/B45   <- as written in B46  fmt #,##0.00
        values: B=338.2622071
[47] A="Physiotherapist salary cost (source 1)" | J="NPR" | N="I chose to use physiotherapist because that person is probably most qualified to" | O="https://worldsalaries.com/average-physical-therapist-salary-in-nepal/"
    B  entered values: B=1524300  fmt #,##0
[48] A="Physiotherapist salary cost (source 2)" | J="NPR" | O="https://www.payscale.com/research/NP/Job=Physiotherapist/Salary"
    B  entered values: B=294791  fmt #,##0
[49] A="Average"
    B  =AVERAGE(B47:B48)   <- as written in B49  fmt #,##0
        values: B=909545.5
[50] A="Nepalese rupee conversion to US rate as of Jan 4th 2024" | O="Google finance"
    B  entered values: B=0.00747802
[51] A="Salary cost of physiotherapist in USD"
    B  =B49*B50   <- as written in B51  fmt [$$]#,##0
        values: B=6801.59944
[52] A="Number of physiotherapist required per year" | N="This assumes a physiotherapist can service and train 50 hospitals per year, taking 4 years to build up that capacity, and then the program officer would be in charge of maintaining capacity afterwards"
    B  =(B46/4/50)   <- as written in B52  fmt #,##0.00
        values: B=1.691311035
[53] A="Total cost for physiotherapist trainers per year" | J="$/person"
    B  =B51*B52   <- as written in B53  fmt [$$]#,##0
        values: B=11503.62019
[55] A="2. VARIABLE CHARITY COSTS"
[56] A="Printing the manual for patients" | N="Guess"
    B  entered values: B=0.1  fmt [$$]#,##0.00
[57] A="Cost of PR per patient" | N="(from study in Brazil) - I'm assuming the charity can outsource the PR service to local providers and just reimburse the patient" | O="https://pubmed.ncbi.nlm.nih.gov/24838809/"
    B  entered values: B=75  fmt [$$]#,##0
[58] A="Variable cost per patient"
    B  =B57+B56   <- as written in B58  fmt [$$]#,##0.0
        values: B=75.1
[59] A="Number of people reached, NPV" | J="people"
    B  =B153   <- as written in B59  fmt #,##0
        values: B=328060.4139
[60] A="Total variable costs, NPV" | J="$"
    B  =B59*B58   <- as written in B60  fmt [$$]#,##0
        values: B=24637337.08
[61] A="Total variable costs, NPV, if not successful [Suggest: $0]" | J="$"
    B  entered values: B=0  fmt [$$]#,##0.00
[64] A="2. TOTAL CHARITY COSTS"
[65] A="Total costs if successful" | J="$"
    B  =B39+B28+B60   <- as written in B65  fmt [$$]#,##0
        values: B=26468190.78
[66] A="Total costs if not successful" | J="$"
    B  =B61+B40+B34   <- as written in B66  fmt [$$]#,##0
        values: B=763617.4698
[67] A="Total expected cost per successful charity" | J="$"
    B  =B65+((1-B11)/B11)*B66   <- as written in B67  fmt [$$]#,##0
        values: B=26553037.17
[69] A="3. NON-CHARITY COSTS"
[70] A="Costs to government" | J="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[71] A="Costs to other charities" | J="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[74] A="Effects per [person]"
[75] A="Key assumptions / data"
[76] A="Mean age COPD patient when hospitalized" | N=""The majority of the patients were in the 71-80 age group with the mean age of the patient being 73.5±2.76 years which was in contrast to the study conducted among patients admitted in the tertiary hospital of Nepal which showed the majority in 60-70 years with mean age (68.19±10.36)"" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9446505/#:~:text=The%20majority%20of%20the%20patients,age%20(68.19%C2%B110.36)."
    B  =AVERAGE(73.5,68.19)   <- as written in B76  fmt #,##0.000
        values: B=70.845
[77] A="One year of doubled consumption to DALYs [fixed]" | J="ratio"
    B  =1/2.3   <- as written in B77  fmt #,##0.000
        values: B=0.4347826087
[79] A="Discount rate, for impacts per person [fixed]" | J="%"
    B  entered values: B=0.014  fmt 0.0%
[81] A="Model for patients to live longer and have better quality of life. We are chosing not to include cost-saving effect to hospitals and patients because we are unsure whether this is just a delay in cost, or a true cost-saving"
[82] A="Effect 1: Mortality effect"
[83] A="Mortality rate for COPD 2 years post-exacerbation" | J="count" | O="https://bmcpulmmed.biomedcentral.com/articles/10.1186/s12890-018-0718-1"
    B  entered values: B=0.31  fmt 0.00%
[84] A="Mortality reduction" | C="Normal" | J="e.g. DALYs" | N="In theory this accounts for poor adherence, but there would be an internal validity adjustment for worse adherence when intervention is scaled." | O="https://bmcpulmmed.biomedcentral.com/articles/10.1186/s12890-018-0718-1"
    B  entered values: B=0.42  fmt 0.0%
    D  =1-0.98   <- as written in D84  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.02
    E  =1-0.35   <- as written in E84  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.65
    K:L  entered values: K=0.335, L=0.335  fmt 0.00
    F:I  EMPTY (no value, no formula)
[85] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | J="% change"
    B  entered values: B=-0.15  fmt 0%
[86] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | J="% change"
    B  entered values: B=-0.2  fmt 0%
[87] A="Discounted mortality effect size" | J="e.g. DALYs"
    B  =B84*(1+B85)*(1+B86)   <- as written in B87  fmt 0.0%
        values: B=0.2856
[88] A="Lives saved per patient treated" | J="count/year"
    B  =B83*B87   <- as written in B88  fmt #,##0.00
        values: B=0.088536
[89] A="DALY benefit per patient treated" | N="Mulitplied by DALY weight of saving a 70 year old see standard inputs tab, and discounted by disability weight of moderate COPD"
    B  =B88*7*(1-B92)   <- as written in B89  fmt #,##0.00
        values: B=0.476279412
[90] A="Effect 2: Quality of life effect"
[91] A="Disability weight for Severe COPD" | C="Normal" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5573769/ (appdx table 1)"
    B,K:L  entered values: B=0.4145, K=0.4145, L=0.4145  fmt 0.00
    D:E  entered values: D=0.273, E=0.556  fmt #,##0.00
    F:J  EMPTY (no value, no formula)
[92] A="Disability weight for Moderate COPD" | C="Normal" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5573769/ (appdx table 1)"
    B,K:L  entered values: B=0.2315, K=0.2315, L=0.2315  fmt 0.00
    D:E  entered values: D=0.153, E=0.31  fmt #,##0.00
    F:J  EMPTY (no value, no formula)
[93] A="Change in disability weight from Pulmonary rehabilitation" | N="Based on the fact that patients have clinically relevant improvements in quality of life after PR."
    B  =B91-B92   <- as written in B93  fmt #,##0.00
        values: B=0.183
[94] A="Timing of effect"
[95] A="Impact per person per year"
    B  =B93   <- as written in B95  fmt #,##0.00
        values: B=0.183
[96] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | N="Average life-expectancy of a severe COPD patient post hospitalisation is 6.1 years, I'm halfing the quality of life effect because I assume the patient will not maintain exercises for all those years." | O="https://pubmed.ncbi.nlm.nih.gov/29605217/"
    B  =6.1*0.5   <- as written in B96
        values: B=3.05
[97] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  entered values: B=0
[98] A="Value of impact in year of intervention (discounted), per person"
    B  =IF(B96="ongoing", B95/B$79, B95*((1-(1-B$79)^B96))/(B$79)) *(1-B$79)^(B97)   <- as written in B98  fmt #,##0.00
        values: B=0.5501797869
[100] A="Sum of effects per person reached"
[101] A="Value of impact in year of intervention (discounted), per person" | J="DALYs averted"
    B  =B98+B89   <- as written in B101  fmt #,##0.00
        values: B=1.026459199
[102] A="Percentage of impact that is from mortality reduction"
    B  =B89/B101   <- as written in B102  fmt 0.00%
        values: B=0.4640022833
[103] A="Percentage of impact that is from disability reduction"
    B  =B98/B101   <- as written in B103  fmt 0.00%
        values: B=0.5359977167
[104] A="Costs/Disbenefits to beneficiaries" | B="← If no or only negligible put as "0" and justify reasoning. Suggest for most CEAs do one or other. (Note if costs/disbenefits delayed can use "timing of effect" calculations above)"
[105] A="Health disbenefits per beneficiary per year" | J="[DALY]/person/year"
    B  entered values: B=0  fmt [$$]#,##0.00
[106] A="Cost per beneficiary per year [Optional, delete if a DALY/$ CEA]" | J="$/person/year" | N="We have modeled for the charity to reimburse the costs for PR."
    B  entered values: B=0  fmt [$$]#,##0.00
[107] A="Nepal average salary" | N="See other data tables tab"
    B  entered values: B=757.8396  fmt [$$]#,##0
[108] A="Cost as an Income doubling"
    B  =-B106/B107   <- as written in B108  fmt #,##0.00
        values: B=0
[109] A="Value lost per year (in terms of DALYs)"
    B  =B108*B77   <- as written in B109  fmt #,##0.00
        values: B=0
[110] A="Total impact per person per year, in year of intervention (discounted)" | B="← suggest for most CEAs do one or the other"
[111] A="Total net [health/consumption] impact per person per year" | J="[DALY]/person/year"
    B  =B109+B98+B89   <- as written in B111  fmt #,##0
        values: B=1.026459199
[114] A="Effects, reach of intervention"
[115] A="Key assumptions / data"
[116] A="Population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | J="%" | N="Average of next 15 years population growth rate (see other data tables tab)"
    B  entered values: B=0.009073333  fmt 0.00%
[117] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | J="%"
[118] A="Effective discount rate, for reach of costs over time"
    B  =B18-(B116+B117)   <- as written in B118  fmt 0.0%
        values: B=0.030926667
[119] A="Effective discount rate, for reach of impacts over time"
    B  =B79+B9-(B116+B117)   <- as written in B119  fmt 0.0%
        values: B=0.01823996697
[121] A="Number of people can reach a year"
[122] A="Number of additional people taking up PR as a result"
[123] A="Population of Nepal" | J="count" | N="See other data table"
    B  entered values: B=30034988  fmt #,##0.00
[124] A="Prevalence in Nepal" | J="% reduction" | O="https://journals.plos.org/globalpublichealth/article?id=10.1371/journal.pgph.0000253"
    B  entered values: B=0.12  fmt 0.00%
[125] A="Prevalence of moderate/severe COPD" | N="Couldn't find specific numbers for nepal so i found this study that had very similar overal prevalence rates, and took a ratio" | O="https://pubmed.ncbi.nlm.nih.gov/10843974/"
    B  =average(3.6%,4.4%,5.2%)   <- as written in B125  fmt 0.00%
        values: B=0.044
[126] A="Number of severe COPD patients" | J="count/year"
    B  =B123*B125   <- as written in B126  fmt #,##0
        values: B=1321539.472
[127] A="Number COPD patients hospitalised per year"
    B  =B126/5   <- as written in B127  fmt #,##0
        values: B=264307.8944
[128] A="Mortality rates of hospitalisation" | C="Normal" | O="https://journals.sagepub.com/doi/full/10.1177/1479973121994572"
    B  entered values: B=0.13  fmt 0.00%
    D:E  entered values: D=0.06, E=0.2  fmt 0%
    K:L  entered values: K=0.13, L=0.13  fmt 0.00
    F:J  EMPTY (no value, no formula)
[129] A="Number of hospitilisation survivors" | N="This represents the upper bound of people we can serve"
    B  =B127*(1-B128)   <- as written in B129  fmt #,##0.00
        values: B=229947.8681
[130] A="Baseline availability of pulmonary rehabilitation" | N="From a survey of 150 doctors" | O="https://onlinelibrary.wiley.com/doi/full/10.1111/crj.13468"
    B  entered values: B=0.401  fmt 0.00%
[131] A="% increase in pulmonary rehabilitation uptake" | N="A hospital education campaign had 65% and COPD manual for patients had 18% effect sizes" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6214582/"
    B  =65%*(1+18%)   <- as written in B131  fmt 0.00%
        values: B=0.767
[132] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="Normal" | J="% change"
    B,K:L  entered values: B=-0.2, K=-0.2, L=-0.2  fmt 0.00
    D  entered values: D=-0.6  fmt 0%
    E  =20%   <- as written in E132  fmt 0%
        values: E=0.2
    F:I  EMPTY (no value, no formula)
[133] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="Normal" | J="% change"
    B,K:L  entered values: B=-0.2, K=-0.2, L=-0.2  fmt 0.00
    D  entered values: D=-0.6  fmt 0%
    E  =20%   <- as written in E133  fmt 0%
        values: E=0.2
    F:I  EMPTY (no value, no formula)
[134] A="Discounted effect size in increasing PR uptake" | J="e.g. DALYs"
    B  =B131*(1+B132)*(1+B133)   <- as written in B134  fmt 0.0%
        values: B=0.49088
[135] A="Additional number of people per year using PR because of intervention"
    B  =B129*B130*B134   <- as written in B135  fmt #,##0.00
        values: B=45263.60061
[136] A="Impact timing and calculations"
[137] A="Period 1 – initial scaling"
[138] A="Impact period 1 begins in year __ [suggest: 0, suggest range 0-2]" | J="Year"
    B  entered values: B=0  fmt #,##0
[139] A="Impact period 1 ends (reaches end costs) in year __ [suggest: 2-8]" | J="Year"
    B  entered values: B=4  fmt #,##0
[140] A="Number of people reached in first year of period 1 [suggest: 0]" | J="People"
    B  entered values: B=0  fmt #,##0
[141] A="Number of people reached per year when at scale" | J="People"
    B  =B135   <- as written in B141  fmt #,##0
        values: B=45263.60061
[142] A="Increase per year"
    B  =(B141-B140)/(B139-B138)   <- as written in B142  fmt #,##0
        values: B=11315.90015
[143] A="Total people reached over period 1, NPV, for costs" [note]
    B  =((B140*((1-(1-B$118)^(B139-B138+1))) + B142*((1-(1-B$118)^(B139-B138+1))/(B$118)-1-((B139-B138+1)-1)*(1-B$118)^(B139-B138+1))) /(B$118)) *(1-B$118)^(B138-1)   <- as written in B143  fmt #,##0
        values: B=106320.749
[144] A="Total people reached over period 1, NPV, for impacts" [note]
    B  =((B140*((1-(1-B$119)^(B139-B138+1))) + B142*((1-(1-B$119)^(B139-B138+1))/(B$119)-1-((B139-B138+1)-1)*(1-B$119)^(B139-B138+1))) /(B$119)) *(1-B$119)^(B138-1)   <- as written in B144  fmt #,##0
        values: B=109087.1653
[145] A="Period 2 – running at scale"
[146] A="Impact period 2 begins on year ___ [previous period end +1]" | J="Year"
    B  =B139+1   <- as written in B146  fmt #,##0
        values: B=5
[147] A="Impact period 2 ends on year ___ OR "ongoing" [suggest: 15]" | J="Year"
    B  entered values: B=10
[148] A="Annual number of people reached in period 2" | J="People"
    B  =B141   <- as written in B148  fmt #,##0
        values: B=45263.60061
[149] A="Total people reached over period 2, NPV, for costs" [note] | J="People"
    B  =IF(B147="ongoing", B148/B$118, B148*((1-(1-B$118)^B147))/(B$118)) - B148*((1-(1-B$118)^(B146-1)))/(B$118)   <- as written in B149  fmt #,##0
        values: B=221739.6649
[150] A="Total people reached over period 2, NPV, for impacts" [note] | J="People"
    B  =IF(B147="ongoing", B148/B$119, B148*((1-(1-B$119)^B147))/(B$119)) - B148*((1-(1-B$119)^(B146-1)))/(B$119)   <- as written in B150  fmt #,##0
        values: B=241073.6315
[152] A="Total reach"
[153] A="Total people reached, NPV, for costs" [note] | J="People"
    B  =B149+B143   <- as written in B153  fmt #,##0
        values: B=328060.4139
[154] A="Total people reached, NPV, for impacts" [note]
    B  =B150+B144   <- as written in B154  fmt #,##0
        values: B=350160.7968
[157] A="Results"
[159] A="[DALY/$/impact] per person reached per year" | J="[DALY]/person/year"
    B  =B111   <- as written in B159  fmt #,##0
        values: B=1.026459199
[161] A="Charity costs-effectiveness when at scale (not discounting)"
[162] A="Number of people reached per year when at scale" | J="People/year"
    B  =B148   <- as written in B162  fmt #,##0
        values: B=45263.60061
[163] A="[DALY,$,impact] per year when at scale" | J="[DALY]/year"
    B  =B162*B159   <- as written in B163  fmt #,##0
        values: B=46461.23923
[164] A="Cost per year when at scale (charity costs only)" | J="$/year"
    B  =B162*B58+B38   <- as written in B164  fmt [$$]#,##0
        values: B=3660800.026
[165] A="Cost effectiveness per year when at scale ($/DALY)" | J="$/[DALY]"
    B  =B164/B163   <- as written in B165  fmt [$$]#,##0
        values: B=78.79256101
[166] A="Cost effectiveness per year when at scale (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B165)   <- as written in B166  fmt [$$]#,##0
        values: B=12.69155346
[168] A="Charity costs-effectiveness"
[169] A="Number of people reached total, NPV" | J="People"
    B  =B$154   <- as written in B169  fmt #,##0
        values: B=350160.7968
[170] A="DALY total, NPV" | J="[DALY]"
    B  =B$159*B169   <- as written in B170  fmt #,##0
        values: B=359425.771
[171] A="Cost total, NPV" | J="$"
    B  =B$67   <- as written in B171  fmt [$$]#,##0
        values: B=26553037.17
[172] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B171/B170   <- as written in B172  fmt [$$]#,##0
        values: B=73.87627518
[173] A="Cost effectiveness (DALY/$1000)" | C="output" | J="[DALY]/$1000"
    B  =1000*(1/B172)   <- as written in B173  fmt #,##0.00
        values: B=13.53614537
[174]
    B  ="Use this box ''B"&CELL("row",B173)&"'' ↑ for Dagger"   <- as written in B174
        values: B=Use this box ''B173'' ↑ for Dagger
[177] A="Charity costs in case where charity is successful"
[178] A="Number of people reached total, NPV" | J="People"
    B  =B$154   <- as written in B178  fmt #,##0
        values: B=350160.7968
[179] A="[DALY/$/impact] total, NPV" | J="[DALY]"
    B  =B$159*B178   <- as written in B179  fmt #,##0
        values: B=359425.771
[180] A="Cost total of a single successful charity, NPV" | J="$"
    B  =B$65   <- as written in B180  fmt [$$]#,##0
        values: B=26468190.78
[181] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B180/B179   <- as written in B181  fmt [$$]#,##0
        values: B=73.64021424
[182] A="Cost effectiveness (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B181)   <- as written in B182  fmt [$$]#,##0
        values: B=13.57953681
[185] A="Charity costs ignoring counterfactuals"
[186] A="Number of people reached total, NPV" | J="People"
    B  =B$153   <- as written in B186  fmt #,##0
        values: B=328060.4139
[187] A="[DALY/$/impact] total, NPV" | J="[DALY]"
    B  =B$159*B186   <- as written in B187  fmt #,##0
        values: B=336740.6297
[188] A="Cost total of a single successful charity, NPV" | J="$"
    B  =B$67   <- as written in B188  fmt [$$]#,##0
        values: B=26553037.17
[189] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B188/B187   <- as written in B189  fmt [$$]#,##0
        values: B=78.85308403
[190] A="Cost effectiveness (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B189)   <- as written in B190  fmt [$$]#,##0
        values: B=12.68181216
[193] A="Charity costs and government costs"
[194] A="Cost-effectiveness, total costs (DALYs/$1000)"
    B  =1/B193*1000   <- as written in B194  fmt #,##0.00
        values: B=#DIV/0!
```
