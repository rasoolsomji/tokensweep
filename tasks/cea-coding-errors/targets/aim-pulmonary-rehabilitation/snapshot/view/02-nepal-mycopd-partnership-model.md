# Nepal myCOPD partnership model

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Expected" | C="UseCarlo" | D="p05" | E="p95" | F="Param1" | G="Param2" | H="Param3" | I="NO EDIT" | J="Units" | K="Distr. mean" | L="Distr. median" | N="Description" | O="Source" | P="Comments" | Q="Replies"
    A  =IFERROR(IF(K4*L4*SUM(I3:I)+COUNTA(I3:I)=0,"Inputs",1/0),"YOU HAVE EDITED ROWS J K or L – PLEASE DO NOT DO THIS")   <- as written in A1
        values: A=Inputs
[2] A="Description of intervention" | I="DO NOT EDIT COLUMN" | K="FORMULA DO NOT EDIT THIS COLUMN"
[3] A="Charity would advocate for national policy, hire program officers to educate and train hospital staff of the importance of PR, as well as provide manuals to be distributed to patients, Charity is also expected to pay to cover the costs of PR.. This is aimed to increase pulmonary rehabilitation uptake/referral at outpatients, targeted towards severe COPD patients who just had hospitalisation and ex…"
[4] A="Modelled for Nepal"
    K  =SWITCH(C4:C278, "Normal", (D4:D278+E4:E278)/2, "Lognormal", EXP((LN(D4:D278)+LN(E4:E278))/2 + ((LN(E4:E278)-(LN(D4:D278)+LN(E4:E278))/2)/1.645)^2/2), "Beta", F4:F278/(F4:F278+G4:G278), "", "", "output", "")   <- as written in K4  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=
    L  =SWITCH(C4:C278, "Normal", (D4:D278+E4:E278)/2, "Lognormal", EXP((LN(D4:D278)+LN(E4:E278))/2), "Beta", "Not Implemented", "", "", "output", "")   <- as written in L4  (pattern 2 of 2 in this row)  fmt 0.00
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
[14] A="Costs"
[15] A="Key assumptions"
[16] A="Discount rate, for costs [keep fixed in all CEAs]" | J="%"
    B  entered values: B=0.04  fmt 0.0%
[18] A="1. FIXED CHARITY COSTS"
[19] A="Period 1 – initial scaling" | N="This section assumes a linear increase in fixed costs during the scaling period"
[20] A="Cost period 1 begins in year __ [fixed]" | J="Year"
    B  entered values: B=1  fmt #,##0
[21] A="Cost period 1 ends in year __ [suggest: 2-5; min: 2]" | C="Normal" | J="Year" | N="Period inclusive of this year"
    B,D:E  entered values: B=3, D=2, E=4  fmt #,##0
    K:L  entered values: K=3, L=3  fmt 0.00
    F:I  EMPTY (no value, no formula)
[22] A="Costs at period 1 start [fixed, based on CE grant sizes]" | C="LogNormal" | J="$" | N="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k" | O="-"
    B,D:E  entered values: B=130000, D=100000, E=170000  fmt [$$]#,##0
    K:L  entered values: K=132090.9587, L=130384.0481  fmt 0
    F:I  EMPTY (no value, no formula)
[23] A="Costs at period 1 end [default: $280,000]" | C="LogNormal" | J="$" | N="280k is standard fixed costs, covers around 4 fulltime staff + cost of additional program managers in Nepal Assume founders will be in charge of doing national advocacy."
    B  =280000+B37   <- as written in B23  fmt [$$]#,##0
        values: B=300199.1836
    D:E  entered values: D=150000, E=400000  fmt [$$]#,##0
    K:L  entered values: K=256079.77, L=244948.9743  fmt 0.00
    F:I  EMPTY (no value, no formula)
[24] A="Total fixed costs over period 1, NPV" | J="$"
    B  =B28*(1-B$16)^(B20-1)   <- as written in B24  fmt [$$]#,##0
        values: B=613159.1758
[25] A="Increase per year" | J="$"
    B  =(B23-B22)/(B21-B20)   <- as written in B25  fmt [$$]#,##0
        values: B=85099.59181
[26] A="Total length of period" | J="years"
    B  =B21-B20+1   <- as written in B26  fmt #,##0.00
        values: B=3
[27] A="Cumulative discount multiplier over period" | J="%"
    B  =(1-B$16)^B26   <- as written in B27  fmt 0.00%
        values: B=0.884736
[28] A="Total fixed costs of period at starting year of period" | J="$" | N="Formula based on SUM (a+kb)r^k, where k is variable 0→year (C10) and a is base cost (C19) and b is annual addition (C14) and r is the discount rate (C5)"
    B  =((B22*((1-B27)) + B25*((1-B27)/(B$16)-1-(B26-1)*B27)) /(B$16))   <- as written in B28  fmt [$$]#,##0
        values: B=613159.1758
[29] A="Total fixed costs over period, NPV (single line formula version)" | J="$"
    B  =((B22*((1-(1-B$16)^(B21-B20+1))) + ((B23-B22)/(B21-B20))*((1-(1-B$16)^(B21-B20+1))/(B$16)-1-((B21-B20+1)-1)*(1-B$16)^(B21-B20+1))) /(B$16)) *(1-B$91)^(B20-1)   <- as written in B29  fmt [$$]#,##0
        values: B=613159.1758
[30] A="Total fixed costs over period 1, NPV, if not successful" | J="$"
    B  =IF(B$12<B20,0, IF(B$12>B21,B24, ((B22*((1-(1-B$16)^(B$12-B20+1))) + B25*((1-(1-B$16)^(B$12-B20+1))/(B$16)-1-((B$12-B20+1)-1)*(1-B$16)^(B$12-B20+1))) /(B$16)) *(1-B$16)^(B20-1) ))   <- as written in B30  fmt [$$]#,##0
        values: B=613159.1758
[31] A="Period 2 – ongoing costs"
[32] A="Cost period 2 begins in year ___ [previous period end +1]" | J="Year"
    B  =B21+1   <- as written in B32  fmt #,##0
        values: B=4
[33] A="Cost period 2 ends on year ___ OR "ongoing" [suggest: 16]" | C="LogNormal" | J="Year"
    B,D:E  entered values: B=10, D=1, E=4
    K:L  entered values: K=2.185668785, L=2  fmt 0.00
    F:I  EMPTY (no value, no formula)
[34] A="Annual fixed costs in this period" | J="$" | O="-"
    B  =B23   <- as written in B34  fmt [$$]#,##0
        values: B=300199.1836
[35] A="Total fixed costs over period 2, NPV" | J="$"
    B  =(IF(B33="ongoing", B34/B$16, B34*((1-(1-B$16)^B33))/(B$16)) - B34*((1-(1-B$16)^(B32-1)))/(B$16)) *(1-B$16)^(B32-1)   <- as written in B35  fmt [$$]#,##0
        values: B=1460141.981
[36] A="Total fixed costs over period 2, NPV, if not successful" | J="$"
    B  =IF(B$12<B32,0,IF(B$12>B33,B35, B34*((1-(1-B$16)^B$12))/(B$16) - B34*((1-(1-B$16)^(B32-1)))/(B$16) )) *(1-B$16)^(B32-1)   <- as written in B36  fmt [$$]#,##0
        values: B=234983.2494
[37] A="Software maintenance costs" | C="LogNormal" | N="Tom Wilksinson said the maintenance is mainly having a local medical personnel make sure the program is updated to local medical guidance"
    B  entered values: B=20199.18362  fmt [$$]#,##0
    D:E  entered values: D=5000, E=50000  fmt #,##0
    K:L  entered values: K=20199.18362, L=15811.3883  fmt 0.00
    F:J  EMPTY (no value, no formula)
[38] A="One off reaching new jurisdiction costs" | C="LogNormal" | N="This cost supposedly includes costs associated with training hospital staff to refer patients" | O="From interview with my COPD https://otter.ai/ (address removed)"
    B  entered values: B=183136.0255  fmt [$$]#,##0
    D:E  entered values: D=100000, E=300000  fmt #,##0
    K:L  entered values: K=183136.0255, L=173205.0808  fmt 0.00
    F:J  EMPTY (no value, no formula)
[40] A="2. VARIABLE CHARITY COSTS"
[41] A="Physiotherapist salary costs"
[42] A="Average number of beds per Hospital" | J="No. of beds" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8935543/"
    B  =average(54,55)   <- as written in B42  fmt #,##0.00
        values: B=54.5
[43] A="Median length of stay in hospital" | J="days"
    B  entered values: B=5  fmt #,##0.00
[44] A="Patients per hospital per year" | N="According to this study, 124 patients were registered in two hospitals within the span of 46 days" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8935543/"
    B  =124/2*(46/365)*100   <- as written in B44  fmt #,##0.00
        values: B=781.369863
[45] A="Number of hospitals needed to serve all COPD hospitalisations"
    B  =B148/B44   <- as written in B45  fmt #,##0.00
        values: B=338.2622071
[46] A="Physiotherapist salary cost (source 1)" | J="NPR" | N="I chose to use physiotherapist because that person is probably most qualified to" | O="https://worldsalaries.com/average-physical-therapist-salary-in-nepal/"
    B  entered values: B=1524300  fmt #,##0
[47] A="Physiotherapist salary cost (source 2)" | J="NPR" | O="https://www.payscale.com/research/NP/Job=Physiotherapist/Salary"
    B  entered values: B=294791  fmt #,##0
[48] A="Average"
    B  =AVERAGE(B46:B47)   <- as written in B48  fmt #,##0
        values: B=909545.5
[49] A="Nepalese rupee conversion to US rate as of Jan 4th 2024" | O="Google finance"
    B  entered values: B=0.00747802
[50] A="Salary cost of physiotherapist in USD"
    B  =B48*B49   <- as written in B50  fmt [$$]#,##0
        values: B=6801.59944
[51] A="Number of physiotherapist required per year" | N="This assumes a physiotherapist can service and train 50 hospitals per year, taking 4 years to build up that capacity, and then the program officer would be in charge of maintaining capacity afterwards"
    B  =(B45/4/50)   <- as written in B51  fmt #,##0.00
        values: B=1.691311035
[52] A="Total cost for physiotherapist trainers per year" | J="$/person"
    B  =B50*B51   <- as written in B52  fmt [$$]#,##0
        values: B=11503.62019
[53] A="Programme officer cost" | N="The program officer should be in charge of following up with hospitals to get referrals for patients to join the program"
[54] A="Programme coordinator Salary (in health sector)" | J="NPR" | O="https://worldsalaries.com/average-salary-in-nepal/"
    B  entered values: B=471700  fmt [$$]#,##0
[55] A="Project manager salary (in health sector)" | J="NPR" | O="https://worldsalaries.com/average-salary-in-nepal/"
    B  entered values: B=1122500  fmt [$$]#,##0
[56] A="Program coordinator salary (for NGO)" | J="NPR"
    B  entered values: B=760000  fmt [$$]#,##0
[57] A="Program manager salary (for NGO)" | C="LogNormal" | J="NPR" | O="https://www.payscale.com/research/NP/Job=Program_Manager%2C_Non-Profit_Organization/Salary"
    B  entered values: B=1000000  fmt [$$]#,##0
    D:E  entered values: D=397000, E=2000000
    K:L  entered values: K=1005454.758, L=891066.7764  fmt 0.00
    F:I  EMPTY (no value, no formula)
[58] A="Average expected salary of a program person" | J="NPR"
    B  =AVERAGE(B54:B57)   <- as written in B58  fmt [$$]#,##0
        values: B=838550
[59] A="Salary cost of program person in USD"
    B  =B58*B49   <- as written in B59  fmt [$$]#,##0
        values: B=6270.693671
[60] A="program officer to physiotherapist ratio" | N="Assume that one program officer is needed to manage 8 physiotherapists"
    B  entered values: B=8  fmt 0.00
[61] A="Data storage cost app running costs" | C="LogNormal" | N="According to ChatGPT, I haven't been able to find better sources" | O="https://chatgpt.com/share/778ec037-cf58-40af-a4f0-287d176e6f20"
    B,K:L  entered values: B=0.2019918362, K=0.2019918362, L=0.158113883  fmt 0.00
    D:E  entered values: D=0.05, E=0.5
    F:J  EMPTY (no value, no formula)
[62] A="Number of people per group session" | C="LogNormal"
    B,K:L  entered values: B=14.20531859, K=14.20531859, L=12.24744871  fmt 0.00
    D:E  entered values: D=5, E=30
    F:J  EMPTY (no value, no formula)
[63] A="Number of sessions per week per patient" | C="LogNormal"
    B,K:L  entered values: B=1.643665271, K=1.643665271, L=1.58113883  fmt 0.00
    D:E  entered values: D=1, E=2.5
    F:J  EMPTY (no value, no formula)
[64] A="Number of sessions per week per therapist" | C="Normal"
    B,K:L  entered values: B=20, K=20, L=20  fmt 0.00
    D:E  entered values: D=10, E=30
    F:J  EMPTY (no value, no formula)
[65] A="Number of weeks each therapist works" | C="Normal"
    B,K:L  entered values: B=50, K=50, L=50  fmt 0.00
    D:E  entered values: D=49, E=51
    F:J  EMPTY (no value, no formula)
[66] A="Number of months patient needs to do this for" | C="LogNormal"
    B,K:L  entered values: B=7.404487819, K=7.404487819, L=7.348469228  fmt 0.00
    D:E  entered values: D=6, E=9
    F:J  EMPTY (no value, no formula)
[67] A="Number of people a therapist would serve per year"
    B  =B62*B64*(12/B66)*(1/B63)*(B65/52)   <- as written in B67  fmt #,##0.00
        values: B=269.35217
[68] A="Cost per patient (therapy cost only)"
    B  =B50/B67   <- as written in B68  fmt [$$]#,##0
        values: B=25.25169721
[69] A="cost per patient including manager and storage"
    B  =B61   <- as written in B69  fmt [$$]#,##0.00
        values: B=0.2019918362
[70] A="Printing the manual for patients" | N="Guess"
    B  entered values: B=0.1  fmt [$$]#,##0.00
[71] A="Cost of PR per patient" | N="(from study in Brazil) - I'm assuming the charity can outsource the PR service to local providers and just reimburse the patient" | O="https://pubmed.ncbi.nlm.nih.gov/24838809/"
    B  entered values: B=75  fmt [$$]#,##0
[72] A="Variable cost per patient"
    B  =B69   <- as written in B72  fmt [$$]#,##0.0
        values: B=0.2019918362
[73] A="Number of people reached, NPV" | J="people"
    B  =B175   <- as written in B73  fmt #,##0
        values: B=28071.63332
[74] A="Total variable costs, NPV" | J="$"
    B  =B73*B69   <- as written in B74  fmt [$$]#,##0
        values: B=5670.24076
[75] A="Total variable costs, NPV, if not successful [Suggest: $0]" | J="$"
    B  entered values: B=0  fmt [$$]#,##0.00
[78] A="2. TOTAL CHARITY COSTS"
[79] A="Total costs if successful" | J="$"
    B  =B35+B24+B74   <- as written in B79  fmt [$$]#,##0
        values: B=2078971.398
[80] A="Total costs if not successful" | J="$"
    B  =B75+B36+B30   <- as written in B80  fmt [$$]#,##0
        values: B=848142.4252
[81] A="Total expected cost per successful charity" | J="$"
    B  =B79+((1-B11)/B11)*B80   <- as written in B81  fmt [$$]#,##0
        values: B=2173209.445
[82] A="Total cost per successful charity including cost of reaching new jurisdiction"
    B  =B81+B38   <- as written in B82  fmt [$$]#,##0
        values: B=2356345.471
[83] A="3. NON-CHARITY COSTS"
[84] A="Costs to government" | J="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[85] A="Costs to other charities" | J="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[86] A="Effects per [person]"
[87] A="Key assumptions / data"
[88] A="Mean age COPD patient when hospitalized" | N=""The majority of the patients were in the 71-80 age group with the mean age of the patient being 73.5±2.76 years which was in contrast to the study conducted among patients admitted in the tertiary hospital of Nepal which showed the majority in 60-70 years with mean age (68.19±10.36)"" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9446505/#:~:text=The%20majority%20of%20the%20patients,age%20(68.19%C2%B110.36)."
    B  =AVERAGE(73.5,68.19)   <- as written in B88  fmt #,##0.0
        values: B=70.845
[89] A="One year of doubled consumption to DALYs [fixed]" | J="ratio"
    B  =1/2.3   <- as written in B89  fmt #,##0.000
        values: B=0.4347826087
[91] A="Discount rate, for impacts per person [fixed]" | J="%"
    B  entered values: B=0.014  fmt 0.0%
[93] A="Model for patients to live longer and have better quality of life. We are chosing not to include cost-saving effect to hospitals and patients because we are unsure whether this is just a delay in cost, or a true cost-saving"
[94] A="Adherence rate" | C="Normal" | N="93% of people completed the program for telerehabilitation (not used because it's baked into effect sizes of RCT)" | O="https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD013040.pub2/full#CD013040-fig-0006"
    B,D:E  entered values: B=0.93, D=0.8, E=0.96  fmt 0%
    K:L  entered values: K=0.88, L=0.88  fmt 0.00
    F:J  EMPTY (no value, no formula)
[95] A="Effect 1: Mortality effect"
[96] A="Mortality rate for COPD 2 years post-exacerbation" | J="count" | O="https://bmcpulmmed.biomedcentral.com/articles/10.1186/s12890-018-0718-1"
    B  entered values: B=0.31  fmt 0%
[97] A="Mortality reduction" | C="Normal" | J="e.g. DALYs" | N="In theory this accounts for poor adherence, but there would be an internal validity adjustment for worse adherence when intervention is scaled. Also this is from studies of in-person rehabilitation. But other meta-analysis have shown that telerehabilitation is not inferior https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD013040.pub2/full#CD013040-fig-0006 The follow up times for mortali…" | O="https://bmcpulmmed.biomedcentral.com/articles/10.1186/s12890-018-0718-1"
    B  entered values: B=0.42  fmt 0%
    D  =1-0.98   <- as written in D97  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.02
    E  =1-0.35   <- as written in E97  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.65
    K:L  entered values: K=0.335, L=0.335  fmt 0.00
    F:I  EMPTY (no value, no formula)
[98] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | J="% change"
    B  entered values: B=-0.15  fmt 0%
[99] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | J="% change"
    B  entered values: B=-0.2  fmt 0%
[100] A="Discounted mortality effect size" | J="e.g. DALYs"
    B  =B97*(1+B98)*(1+B99)   <- as written in B100  fmt 0.0%
        values: B=0.2856
[101] A="Lives saved per patient treated" [note] | J="count/year"
    B  =B96*B100   <- as written in B101  fmt #,##0.00
        values: B=0.088536
[102] A="DALY benefit from lives saved per patient treated/reached" [note] | N="Mulitplied by DALY weight of saving a 70 year old see standard inputs tab, and discounted by disability weight of moderate COPDAverage life-expectancy of a severe COPD patient post hospitalisation is 6.1 years. +discount on their quality of life having severe COPD." | O="https://pubmed.ncbi.nlm.nih.gov/29605217/"
    B  =B101*6.1*(1-B104)   <- as written in B102  fmt #,##0.00
        values: B=0.3162107508
[103] A="Effect 2: Quality of life effect"
[104] A="Disability weight for Severe COPD" | C="Normal" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5573769/ (appdx table 1)"
    B,K:L  entered values: B=0.4145, K=0.4145, L=0.4145  fmt 0.00
    D:E  entered values: D=0.273, E=0.556  fmt #,##0.00
    F:J  EMPTY (no value, no formula)
[105] A="Disability weight for Moderate COPD" | C="Normal" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5573769/ (appdx table 1)"
    B,K:L  entered values: B=0.2315, K=0.2315, L=0.2315  fmt 0.00
    D:E  entered values: D=0.153, E=0.31  fmt #,##0.00
    F:J  EMPTY (no value, no formula)
[106] A="Change in disability weight from Pulmonary rehabilitation" | N="Based on the fact that patients have clinically relevant improvements in quality of life after PR."
    B  =B104-B105   <- as written in B106  fmt #,##0.00
        values: B=0.183
[107] A="Discount for disability effect" | N="Probably unable to fully help patients go from severe to moderate COPD."
    B  entered values: B=-0.4  fmt 0%
[108] A="QALY benefit from PR Paper 1" | C="Normal" | N="Paper Based in the UK from (2001)" | O="https://thorax.bmj.com/content/56/10/779.long"
    B,K:L  entered values: B=0.03, K=0.03, L=0.03  fmt 0.00
    D:E  entered values: D=0.002, E=0.058  fmt #,##0.000
    F:J  EMPTY (no value, no formula)
[109] A="QALY benefit from PR Paper 2" | N="Based in spain (more recent (2023)" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10697305/"
    B  entered values: B=0.107  fmt 0.00
[110] A="QALY benefit from physical activity paper 3" | N="This paper did a lit review looking at physical activity, but it's obviously not exactly like PR. Perhaps if we have maintenance program this would be kinda comparable" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6339649/"
    B  =0.66   <- as written in B110  fmt 0.00
        values: B=0.66
[111] A="GOLD catagory weight" | N="Both lower internal validity"
    B  entered values: B=0.1  fmt 0%
[112] A="Paper 1 weight" | N="High internal validity but really old paper"
    B  entered values: B=0.3  fmt 0%
[113] A="Paper 2 weight" [note] | N="This is the most recent paper looking with high internal validity for the method, so highest weighting."
    B  entered values: B=0.5  fmt 0%
[114] A="Paper 3 weight" | N="Both lower internal validity"
    B  entered values: B=0.1  fmt 0%
[116] A="Timing of effect"
[117] A="Impact per person per year"
    B  =(B106*(1+B107)*B111)+B108*B112+B109*B113+B110*B114   <- as written in B117  fmt #,##0.00
        values: B=0.13948
[118] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | N="Average life-expectancy of a severe COPD patient post hospitalisation is 6.1 years, I'm halfing the quality of life effect because I assume the patient will not maintain exercises for all those years." | O="https://pubmed.ncbi.nlm.nih.gov/29605217/"
    B  =6.1*0.5   <- as written in B118  fmt #,##0.00
        values: B=3.05
[119] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  entered values: B=0  fmt #,##0.00
[120] A="Value of impact in year of intervention (discounted), per person"
    B  =IF(B118="ongoing", B117/B$91, B117*((1-(1-B$91)^B118))/(B$91)) *(1-B$91)^(B119)   <- as written in B120  fmt #,##0.00
        values: B=0.4193392168
[122] A="Sum of effects per person reached"
[123] A="Value of impact in year of intervention (discounted), per person" | J="DALYs averted"
    B  =(B120+B102)*B94   <- as written in B123  fmt #,##0.00
        values: B=0.6840614699
[124] A="Percentage of impact that is from mortality reduction"
    B  =(B102*B94)/B123   <- as written in B124  fmt 0.0%
        values: B=0.4298970358
[125] A="Percentage of impact that is from disability reduction"
    B  =(B120*B94)/B123   <- as written in B125  fmt 0.0%
        values: B=0.5701029642
[126] A="Costs/Disbenefits to beneficiaries"
[127] A="Health disbenefits per beneficiary per year" | J="[DALY]/person/year"
    B  entered values: B=0  fmt [$$]#,##0.00
[128] A="Cost per beneficiary per year [Optional, delete if a DALY/$ CEA]" | J="$/person/year" | N="We have modeled for the charity to reimburse the costs for PR."
    B  entered values: B=0  fmt [$$]#,##0.00
[129] A="Nepal average salary" | N="See other data tables tab"
    B  entered values: B=757.8396  fmt [$$]#,##0
[130] A="Cost as an Income doubling"
    B  =-B128/B129   <- as written in B130  fmt #,##0.00
        values: B=0
[131] A="Value lost per year (in terms of DALYs)"
    B  =B130*B89   <- as written in B131  fmt #,##0.00
        values: B=0
[132] A="Total impact per person per year, in year of intervention (discounted)"
[133] A="Total net [health/consumption] impact per person per year" | J="[DALY]/person/year"
    B  =B131+B120+B102   <- as written in B133  fmt #,##0.00
        values: B=0.7355499676
[134] A="Effects, reach of intervention"
[135] A="Key assumptions / data"
[136] A="Population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | J="%" | N="Average of next 15 years population growth rate (see other data tables tab)"
    B  entered values: B=0.009073333  fmt 0.00%
[137] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | J="%" | N="The DALY rate increased by 22% from 2010 to 2021 in NEPAL. This is equivalent to a annual compound growth rate of 1.82%." | O="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2021-permalink/0cb8e10c0ba0e6fbbfd058ea7cf8269e"
    B  entered values: B=0.0182  fmt 0.00%
[138] A="Increase in smartphone penetration annual" | N="Smartphone and mobile internet connection adoption is increasing at 1.7%-2.3% globally (GSMA, 2024)."
    B  entered values: B=0.02  fmt 0.00%
[139] A="Effective discount rate, for reach of costs over time"
    B  =B16   <- as written in B139  fmt 0.0%
        values: B=0.04
[140] A="Effective discount rate, for reach of impacts over time"
    B  =B91+B9-(B136+B137)-B138   <- as written in B140  fmt 0.000%
        values: B=-0.01996003303
[142] A="Number of people can reach a year"
[143] A="Number of additional people taking up PR as a result"
[144] A="Population of Nepal" | J="count" | N="See other data table"
    B  entered values: B=30034988  fmt #,##0
[145] A="Prevalence in Nepal" | J="% reduction" | O="https://journals.plos.org/globalpublichealth/article?id=10.1371/journal.pgph.0000253"
    B  entered values: B=0.12  fmt 0.0%
[146] A="Prevalence of moderate/severe COPD" | N="Couldn't find specific numbers for nepal so i found this study that had very similar overal prevalence rates, and took a ratio" | O="https://pubmed.ncbi.nlm.nih.gov/10843974/"
    B  =average(3.6%,4.4%,5.2%)   <- as written in B146  fmt 0.0%
        values: B=0.044
[147] A="Number of severe COPD patients" | J="count/year"
    B  =B144*B146   <- as written in B147  fmt #,##0
        values: B=1321539.472
[148] A="Number COPD patients hospitalised per year" [note] | N=""The average annual rate of exacerbations in well-characterized COPD cohorts is between 0.85 and 1.30 episodes (6–8), but individual patients vary significantly in their propensity to experience exacerbations, with the “frequent exacerbator” trait considered to be relatively stable over time (7). Exacerbations also vary in severity, with current consensus reports categorizing them as mild (symptom…" | O="https://academic.oup.com/aje/article/184/9/681/2332840"
    B  =B147/5   <- as written in B148  fmt #,##0
        values: B=264307.8944
[149] A="Mortality rates of hospitalised patients" [note] | C="LogNormal" | N=""Two studies reported mortality rates ranging from 6–20% in patients admitted to hospital with COPD. Another study reported a 90-day mortality rate of 32% for patients admitted to the hospital with any complication with an accompanying diagnosis of COPD or asthma." This is also consistent with wider studies: https://erj.ersjournals.com/content/37/3/508#:~:text=Previous%20studies%20have%20estimated…" | O="https://journals.sagepub.com/doi/full/10.1177/1479973121994572"
    B  entered values: B=0.1577127401  fmt 0.00%
    D:E  entered values: D=0.06, E=0.32  fmt 0%
    K:L  entered values: K=0.1577127401, L=0.1385640646  fmt 0.00
    F:J  EMPTY (no value, no formula)
[150] A="Number of hospitilisation survivors" | N="This represents the upper bound of people we can serve"
    B  =B148*(1-B149)   <- as written in B150  fmt #,##0
        values: B=222623.1721
[151] A="Baseline availability of pulmonary rehabilitation" | N="From a survey of 150 doctors. The percentage of facilities with either pulmonary rehab or immunisation is 40%. I guessed that this would be an overestimate because it'll mostly be immunisation. So I made a guess" | O="https://onlinelibrary.wiley.com/doi/full/10.1111/crj.13468"
    B  entered values: B=0.1  fmt 0%
[152] A="% Of eligible people who will take up pulmonary telerehabilitation" | N="From this seminar, the author of the cochrane paper on telerehabilitation noted that amongst patients who cannot attend in person PR, 50% took up telerehebailitation" | O="https://youtu.be/FhUBq3wLXfU"
    B  =50%   <- as written in B152  fmt 0%
        values: B=0.5
[153] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="Normal" | J="% change"
    B,D  entered values: B=-0.1, D=-0.4  fmt 0%
    E  =20%   <- as written in E153  fmt 0%
        values: E=0.2
    K:L  entered values: K=-0.1, L=-0.1  fmt 0.00
    F:I  EMPTY (no value, no formula)
[154] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="Normal" | J="% change"
    B,D:E  entered values: B=-0.1, D=-0.6, E=0.4  fmt 0%
    K:L  entered values: K=-0.1, L=-0.1  fmt 0.00
    F:I  EMPTY (no value, no formula)
[155] A="Discounted effect size in increasing PR uptake"
    B  =B152*(1+B153)*(1+B154)   <- as written in B155  fmt 0.0%
        values: B=0.405
[156] A="% of people with smartphones" | N="A paper published in 2015 found that the smartphone usage amongst Indian elders aged 55 years old and above is at 5% (Sujata et al. 2015). More recent data from 2019 found that 10% of 45 years old and above use smartphones in India (Statista 2022)." | O="https://sciresol.s3.us-east-2.amazonaws.com/IJST/Articles/2015/Issue-Supplementary-4/Article16.pdf https://www.statista.com/statistics/1135692/india-smartphone-users-by-age-group/"
    B  entered values: B=0.05  fmt 0.0%
[157] A="Additional number of people per year using PR because of intervention"
    B  =B150*(1-B151)*B155*B156   <- as written in B157  fmt #,##0
        values: B=4057.307312
[158] A="Impact timing and calculations"
[159] A="Period 1 – initial scaling"
[160] A="Impact period 1 begins in year __ [suggest: 0, suggest range 0-2]" [note] | J="Year"
    B  entered values: B=0  fmt #,##0
[161] A="Impact period 1 ends (reaches end costs) in year __ [suggest: 2-8]" [note] | J="Year"
    B  entered values: B=4  fmt #,##0
[162] A="Number of people reached in first year of period 1 [suggest: 0]" | J="People"
    B  entered values: B=0  fmt #,##0
[163] A="Number of people reached per year when at scale" | J="People"
    B  =B157   <- as written in B163  fmt #,##0
        values: B=4057.307312
[164] A="Increase per year"
    B  =(B163-B162)/(B161-B160)   <- as written in B164  fmt #,##0
        values: B=1014.326828
[165] A="Total people reached over period 1, NPV, for costs" [note]
    B  =((B162*((1-(1-B$139)^(B161-B160+1))) + B164*((1-(1-B$139)^(B161-B160+1))/(B$139)-1-((B161-B160+1)-1)*(1-B$139)^(B161-B160+1))) /(B$139)) *(1-B$139)^(B160-1)   <- as written in B165  fmt #,##0
        values: B=9355.890994
[166] A="Total people reached over period 1, NPV, for impacts" [note]
    B  =((B162*((1-(1-B$140)^(B161-B160+1))) + B164*((1-(1-B$140)^(B161-B160+1))/(B$140)-1-((B161-B160+1)-1)*(1-B$140)^(B161-B160+1))) /(B$140)) *(1-B$140)^(B160-1)   <- as written in B166  fmt #,##0
        values: B=10554.28215
[167] A="Period 2 – running at scale" [note]
[168] A="Impact period 2 begins on year ___ [previous period end +1]" | J="Year"
    B  =B161+1   <- as written in B168  fmt #,##0
        values: B=5
[169] A="Impact period 2 ends on year ___ OR "ongoing" [suggest: 15]" | J="Year"
    B  entered values: B=10
[170] A="Annual number of people reached in period 2" [note] | J="People"
    B  =B163   <- as written in B170  fmt #,##0
        values: B=4057.307312
[171] A="Total people reached over period 2, NPV, for costs" [note] | J="People"
    B  =IF(B169="ongoing", B170/B$139, B170*((1-(1-B$139)^B169))/(B$139)) - B170*((1-(1-B$139)^(B168-1)))/(B$139)   <- as written in B171  fmt #,##0
        values: B=18715.74233
[172] A="Total people reached over period 2, NPV, for impacts" [note] | J="People"
    B  =IF(B169="ongoing", B170/B$140, B170*((1-(1-B$140)^B169))/(B$140)) - B170*((1-(1-B$140)^(B168-1)))/(B$140)   <- as written in B172  fmt #,##0
        values: B=27696.63505
[174] A="Total reach"
[175] A="Total people reached, NPV, for costs" [note] | J="People"
    B  =B171+B165   <- as written in B175  fmt #,##0
        values: B=28071.63332
[176] A="Total people reached, NPV, for impacts" [note]
    B  =B172+B166   <- as written in B176  fmt #,##0
        values: B=38250.91719
[179] A="Results"
[181] A="[DALY/$/impact] per person reached per year" | J="[DALY]/person/year"
    B  =B133   <- as written in B181  fmt #,##0
        values: B=0.7355499676
[183] A="Charity costs-effectiveness when at scale (not discounting)"
[184] A="Number of people reached per year when at scale" | J="People/year"
    B  =B170   <- as written in B184  fmt #,##0
        values: B=4057.307312
[185] A="[DALY,$,impact] per year when at scale" | J="[DALY]/year"
    B  =B184*B181   <- as written in B185  fmt #,##0
        values: B=2984.352262
[186] A="Cost per year when at scale (charity costs only)" | J="$/year"
    B  =B184*B72+B34   <- as written in B186  fmt [$$]#,##0
        values: B=301018.7266
[187] A="Cost effectiveness per year when at scale ($/DALY)" | J="$/[DALY]"
    B  =B186/B185   <- as written in B187  fmt [$$]#,##0
        values: B=100.8656821
[188] A="Cost effectiveness per year when at scale (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B187)   <- as written in B188  fmt #,##0.00
        values: B=9.914174763
[190] A="Charity costs-effectiveness (Including one-off app development cost)"
[191] A="Number of people reached total, NPV"
    B  =B$176   <- as written in B191  fmt #,##0
        values: B=38250.91719
[192] A="DALY total, NPV"
    B  =B$181*B191   <- as written in B192  fmt #,##0
        values: B=28135.4609
[193] A="Cost total, NPV"
    B  =B$82   <- as written in B193  fmt [$$]#,##0
        values: B=2356345.471
[194] A="Cost effectiveness ($/DALY)"
    B  =B193/B192   <- as written in B194  fmt [$$]#,##0
        values: B=83.75002203
[195] A="Cost effectiveness (DALY/$1000)"
    B  =1000*(1/B194)   <- as written in B195  fmt #,##0.00
        values: B=11.94029537
[196] A="Charity costs-effectiveness"
[197] A="Number of people reached total, NPV" | J="People"
    B  =B$176   <- as written in B197  fmt #,##0
        values: B=38250.91719
[198] A="DALY total, NPV" | J="[DALY]"
    B  =B$181*B197   <- as written in B198  fmt #,##0
        values: B=28135.4609
[199] A="Cost total, NPV" | J="$"
    B  =B$81   <- as written in B199  fmt [$$]#,##0
        values: B=2173209.445
[200] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B199/B198   <- as written in B200  fmt [$$]#,##0
        values: B=77.24093991
[201] A="Cost effectiveness (DALY/$1000)" | C="output" | J="[DALY]/$1000"
    B  =1000*(1/B200)   <- as written in B201  fmt #,##0.00
        values: B=12.94650222
[202]
    B  ="Use this box ''B"&CELL("row",B201)&"'' ↑ for Dagger"   <- as written in B202  fmt #,##0
        values: B=Use this box ''B201'' ↑ for Dagger
[205] A="Charity costs in case where charity is successful"
[206] A="Number of people reached total, NPV" | J="People"
    B  =B$176   <- as written in B206  fmt #,##0
        values: B=38250.91719
[207] A="[DALY/$/impact] total, NPV" | J="[DALY]"
    B  =B$181*B206   <- as written in B207  fmt #,##0
        values: B=28135.4609
[208] A="Cost total of a single successful charity, NPV" | J="$"
    B  =B$79   <- as written in B208  fmt [$$]#,##0
        values: B=2078971.398
[209] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B208/B207   <- as written in B209  fmt [$$]#,##0
        values: B=73.89149959
[210] A="Cost effectiveness (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B209)   <- as written in B210  fmt #,##0.00
        values: B=13.53335642
[213] A="Charity costs ignoring counterfactuals"
[214] A="Number of people reached total, NPV" | J="People"
    B  =B$175   <- as written in B214  fmt #,##0
        values: B=28071.63332
[215] A="[DALY/$/impact] total, NPV" | J="[DALY]"
    B  =B$181*B214   <- as written in B215  fmt #,##0
        values: B=20648.08898
[216] A="Cost total of a single successful charity, NPV" | J="$"
    B  =B$81   <- as written in B216  fmt [$$]#,##0
        values: B=2173209.445
[217] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B216/B215   <- as written in B217  fmt [$$]#,##0
        values: B=105.249907
[218] A="Cost effectiveness (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B217)   <- as written in B218  fmt [$$]#,##0
        values: B=9.501196044
[221] A="Charity costs and government costs"
[222] A="Cost-effectiveness, total costs (DALYs/$1000)"
    B  =1/B221*1000   <- as written in B222  fmt #,##0.00
        values: B=#DIV/0!
```
