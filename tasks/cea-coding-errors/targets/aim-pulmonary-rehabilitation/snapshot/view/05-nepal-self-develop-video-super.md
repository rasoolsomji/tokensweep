# Nepal self-develop (video super

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Expected" | C="UseCarlo" | D="p05" | E="p95" | F="Param1" | G="Param2" | H="Param3" | I="NO EDIT" | J="Units" | K="Distr. mean" | L="Distr. median" | N="Description" | O="Source" | P="Comments" | Q="Replies"
    A  =IFERROR(IF(K4*L4*SUM(I3:I)+COUNTA(I3:I)=0,"Inputs",1/0),"YOU HAVE EDITED ROWS J K or L – PLEASE DO NOT DO THIS")   <- as written in A1
        values: A=Inputs
[2] A="Description of intervention" | I="DO NOT EDIT COLUMN" | K="FORMULA DO NOT EDIT THIS COLUMN"
[3] A="Charity would advocate for national policy, hire program officers to educate and train hospital staff of the importance of PR, as well as provide manuals to be distributed to patients, Charity is also expected to pay to cover the costs of PR.. This is aimed to increase pulmonary rehabilitation uptake/referral at outpatients, targeted towards severe COPD patients who just had hospitalisation and ex…"
[4] A="Modelled for Nepal"
    K  =SWITCH(C4:C283, "Normal", (D4:D283+E4:E283)/2, "Lognormal", EXP((LN(D4:D283)+LN(E4:E283))/2 + ((LN(E4:E283)-(LN(D4:D283)+LN(E4:E283))/2)/1.645)^2/2), "Beta", F4:F283/(F4:F283+G4:G283), "", "", "output", "")   <- as written in K4  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=
    L  =SWITCH(C4:C283, "Normal", (D4:D283+E4:E283)/2, "Lognormal", EXP((LN(D4:D283)+LN(E4:E283))/2), "Beta", "Not Implemented", "", "", "output", "")   <- as written in L4  (pattern 2 of 2 in this row)  fmt 0.00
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
[25] A="Costs at period 1 end [default: $280,000]" | C="LogNormal" | J="$" | N="280k is standard fixed costs, covers around 4 fulltime staff + cost of additional program managers in Nepal Assume founders do national advocacy work"
    B  =280000+B39   <- as written in B25  fmt [$$]#,##0
        values: B=352297.5517
    D:E  entered values: D=150000, E=600000  fmt [$$]#,##0
    K:L  entered values: K=327850.3178, L=300000  fmt 0.00
    F:I  EMPTY (no value, no formula)
[26] A="Total fixed costs over period 1, NPV" | J="$"
    B  =B30*(1-B$18)^(B22-1)   <- as written in B26  fmt [$$]#,##0
        values: B=686180.2485
[27] A="Increase per year" | J="$"
    B  =(B25-B24)/(B23-B22)   <- as written in B27  fmt [$$]#,##0
        values: B=111148.7759
[28] A="Total length of period" | J="years"
    B  =B23-B22+1   <- as written in B28  fmt #,##0.00
        values: B=3
[29] A="Cumulative discount multiplier over period" | J="%"
    B  =(1-B$18)^B28   <- as written in B29  fmt 0.00%
        values: B=0.884736
[30] A="Total fixed costs of period at starting year of period" | J="$" | N="Formula based on SUM (a+kb)r^k, where k is variable 0→year (C10) and a is base cost (C19) and b is annual addition (C14) and r is the discount rate (C5)"
    B  =((B24*((1-B29)) + B27*((1-B29)/(B$18)-1-(B28-1)*B29)) /(B$18))   <- as written in B30  fmt [$$]#,##0
        values: B=686180.2485
[31] A="Total fixed costs over period, NPV (single line formula version)" | J="$"
    B  =((B24*((1-(1-B$18)^(B23-B22+1))) + ((B25-B24)/(B23-B22))*((1-(1-B$18)^(B23-B22+1))/(B$18)-1-((B23-B22+1)-1)*(1-B$18)^(B23-B22+1))) /(B$18)) *(1-B$96)^(B22-1)   <- as written in B31  fmt [$$]#,##0
        values: B=686180.2485
[32] A="Total fixed costs over period 1, NPV, if not successful" | J="$"
    B  =IF(B$12<B22,0, IF(B$12>B23,B26, ((B24*((1-(1-B$18)^(B$12-B22+1))) + B27*((1-(1-B$18)^(B$12-B22+1))/(B$18)-1-((B$12-B22+1)-1)*(1-B$18)^(B$12-B22+1))) /(B$18)) *(1-B$18)^(B22-1) ))   <- as written in B32  fmt [$$]#,##0
        values: B=686180.2485
[33] A="Period 2 – ongoing costs" | B="← Can copy and paste these rows (or section above) to add additional costing periods below"
[34] A="Cost period 2 begins in year ___ [previous period end +1]" | J="Year"
    B  =B23+1   <- as written in B34  fmt #,##0
        values: B=4
[35] A="Cost period 2 ends on year ___ OR "ongoing" [suggest: 16]" | C="LogNormal" | J="Year"
    B,D:E  entered values: B=10, D=1, E=4
    K:L  entered values: K=2.185668785, L=2  fmt 0.00
    F:I  EMPTY (no value, no formula)
[36] A="Annual fixed costs in this period" | J="$" | O="-"
    B  =B25   <- as written in B36  fmt [$$]#,##0
        values: B=352297.5517
[37] A="Total fixed costs over period 2, NPV" | J="$"
    B  =(IF(B35="ongoing", B36/B$18, B36*((1-(1-B$18)^B35))/(B$18)) - B36*((1-(1-B$18)^(B34-1)))/(B$18)) *(1-B$18)^(B34-1)   <- as written in B37  fmt [$$]#,##0
        values: B=1713543.784
[38] A="Total fixed costs over period 2, NPV, if not successful" | J="$"
    B  =IF(B$12<B34,0,IF(B$12>B35,B37, B36*((1-(1-B$18)^B$12))/(B$18) - B36*((1-(1-B$18)^(B34-1)))/(B$18) )) *(1-B$18)^(B34-1)   <- as written in B38  fmt [$$]#,##0
        values: B=275763.6529
[39] A="Software maintenance costs" | C="LogNormal" | N="guess: assumes it needs 1 software developer to maintain"
    B  entered values: B=72297.55174  fmt [$$]#,##0.00
    D:E  entered values: D=50000, E=100000  fmt #,##0
    K:L  entered values: K=72297.55174, L=70710.67812  fmt 0.00
    F:J  EMPTY (no value, no formula)
[40] A="One off App development costs" | C="LogNormal" | O="https://itrexgroup.com/blog/healthcare-app-development-cost/"
    B  entered values: B=173868.5104  fmt [$$]#,##0
    D:E  entered values: D=150000, E=200000  fmt #,##0
    K:L  entered values: K=173868.5104, L=173205.0808  fmt 0.00
    F:J  EMPTY (no value, no formula)
[41] A="One off reaching new jurisdiction costs" | C="LogNormal" | N="This cost supposedly includes costs associated with training hospital staff to refer patients" | O="From interview with my COPD https://otter.ai/ (address removed)"
    B  entered values: B=183136.0255  fmt [$$]#,##0
    D:E  entered values: D=100000, E=300000  fmt #,##0
    K:L  entered values: K=183136.0255, L=173205.0808  fmt 0.00
    F:J  EMPTY (no value, no formula)
[43] A="2. VARIABLE CHARITY COSTS"
[44] A="Physiotherapist salarycosts"
[45] A="Average number of beds per Hospital" | J="No. of beds" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8935543/"
    B  =average(54,55)   <- as written in B45  fmt #,##0.00
        values: B=54.5
[46] A="Median length of stay in hospital" | J="days"
    B  entered values: B=5  fmt #,##0.00
[47] A="Patients per hospital per year" | N="According to this study, 124 patients were registered in two hospitals within the span of 46 days" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8935543/"
    B  =124/2*(46/365)*100   <- as written in B47  fmt #,##0.00
        values: B=781.369863
[48] A="Number of hospitals needed to serve all COPD hospitalisations"
    B  =B153/B47   <- as written in B48  fmt #,##0.00
        values: B=338.2622071
[49] A="Physiotherapist salary cost (source 1)" | J="NPR" | N="I chose to use physiotherapist because that person is probably most qualified to" | O="https://worldsalaries.com/average-physical-therapist-salary-in-nepal/"
    B  entered values: B=1524300  fmt #,##0
[50] A="Physiotherapist salary cost (source 2)" | J="NPR" | O="https://www.payscale.com/research/NP/Job=Physiotherapist/Salary"
    B  entered values: B=294791  fmt #,##0
[51] A="Average"
    B  =AVERAGE(B49:B50)   <- as written in B51  fmt #,##0
        values: B=909545.5
[52] A="Nepalese rupee conversion to US rate as of Jan 4th 2024" | O="Google finance"
    B  entered values: B=0.00747802
[53] A="Salary cost of physiotherapist in USD"
    B  =B51*B52   <- as written in B53  fmt [$$]#,##0
        values: B=6801.59944
[54] A="Number of physiotherapist required per year" | N="This assumes a physiotherapist can service and train 50 hospitals per year, taking 4 years to build up that capacity, and then the program officer would be in charge of maintaining capacity afterwards"
    B  =(B48/4/50)   <- as written in B54  fmt #,##0.00
        values: B=1.691311035
[55] A="Total cost for physiotherapist trainers per year" | J="$/person"
    B  =B53*B54   <- as written in B55  fmt [$$]#,##0
        values: B=11503.62019
[56] A="Programme officer cost" | N="The program officer should be in charge of following up with hospitals to get referrals for patients to join the program"
[57] A="Programme coordinator Salary (in health sector)" | J="NPR" | O="https://worldsalaries.com/average-salary-in-nepal/"
    B  entered values: B=471700  fmt [$$]#,##0
[58] A="Project manager salary (in health sector)" | J="NPR" | O="https://worldsalaries.com/average-salary-in-nepal/"
    B  entered values: B=1122500  fmt [$$]#,##0
[59] A="Program coordinator salary (for NGO)" | J="NPR"
    B  entered values: B=760000  fmt [$$]#,##0
[60] A="Program manager salary (for NGO)" | C="LogNormal" | J="NPR" | O="https://www.payscale.com/research/NP/Job=Program_Manager%2C_Non-Profit_Organization/Salary"
    B  entered values: B=1000000  fmt [$$]#,##0
    D:E  entered values: D=397000, E=2000000
    K:L  entered values: K=1005454.758, L=891066.7764  fmt 0.00
    F:I  EMPTY (no value, no formula)
[61] A="Average expected salary of a program person" | J="NPR"
    B  =AVERAGE(B57:B60)   <- as written in B61  fmt [$$]#,##0
        values: B=838550
[62] A="Salary cost of program person in USD"
    B  =B61*B52   <- as written in B62  fmt [$$]#,##0
        values: B=6270.693671
[63] A="program officer to physiotherapist ratio" | N="Assume that one program officer is needed to manage 8 physiotherapists + do some hospital training work"
    B  entered values: B=8  fmt 0.00
[64] A="Data storage cost app running costs" | C="LogNormal" | N="According to ChatGPT, I haven't been able to find better sources" | O="https://chatgpt.com/share/778ec037-cf58-40af-a4f0-287d176e6f20"
    B,K:L  entered values: B=0.2019918362, K=0.2019918362, L=0.158113883  fmt 0.00
    D:E  entered values: D=0.05, E=0.5
    F:J  EMPTY (no value, no formula)
[67] A="Number of people per group session" | C="LogNormal"
    B,K:L  entered values: B=14.20531859, K=14.20531859, L=12.24744871  fmt 0.00
    D:E  entered values: D=5, E=30
    F:J  EMPTY (no value, no formula)
[68] A="Number of sessions per week per patient" | C="LogNormal"
    B,K:L  entered values: B=1.643665271, K=1.643665271, L=1.58113883  fmt 0.00
    D:E  entered values: D=1, E=2.5
    F:J  EMPTY (no value, no formula)
[69] A="Number of sessions per week per therapist" | C="Normal"
    B,K:L  entered values: B=20, K=20, L=20  fmt 0.00
    D:E  entered values: D=10, E=30
    F:J  EMPTY (no value, no formula)
[70] A="Number of weeks each therapist works" | C="Normal"
    B,K:L  entered values: B=50, K=50, L=50  fmt 0.00
    D:E  entered values: D=49, E=51
    F:J  EMPTY (no value, no formula)
[71] A="Number of months patient needs to do this for" | C="LogNormal"
    B,K:L  entered values: B=7.404487819, K=7.404487819, L=7.348469228  fmt 0.00
    D:E  entered values: D=6, E=9
    F:J  EMPTY (no value, no formula)
[72] A="Number of people a therapist would serve per year"
    B  =B67*B69*(12/B71)*(1/B68)*(B70/52)   <- as written in B72  fmt #,##0.00
        values: B=269.35217
[73] A="Cost per patient (therapy cost only)"
    B  =B53/B72   <- as written in B73  fmt [$$]#,##0
        values: B=25.25169721
[74] A="cost per patient including manager and storage"
    B  =B73+(B62/(B72*B63))+B64   <- as written in B74  fmt [$$]#,##0.00
        values: B=28.36377033
[75] A="Printing the manual for patients" | N="Guess"
    B  entered values: B=0.1  fmt [$$]#,##0.00
[76] A="Cost of PR per patient" | N="(from study in Brazil) - I'm assuming the charity can outsource the PR service to local providers and just reimburse the patient" | O="https://pubmed.ncbi.nlm.nih.gov/24838809/"
    B  entered values: B=75  fmt [$$]#,##0
[77] A="Variable cost per patient"
    B  =B74   <- as written in B77  fmt [$$]#,##0.0
        values: B=28.36377033
[78] A="Number of people reached, NPV" | J="people"
    B  =B180   <- as written in B78  fmt #,##0
        values: B=28071.63332
[79] A="Total variable costs, NPV" | J="$"
    B  =B78*B74   <- as written in B79  fmt [$$]#,##0
        values: B=796217.3603
[80] A="Total variable costs, NPV, if not successful [Suggest: $0]" | J="$"
    B  entered values: B=0  fmt [$$]#,##0.00
[81] A="2. TOTAL CHARITY COSTS"
[82] A="Total costs if successful" | J="$"
    B  =B37+B26+B79   <- as written in B82  fmt [$$]#,##0
        values: B=3195941.393
[83] A="Total costs if not successful" | J="$"
    B  =B80+B38+B32   <- as written in B83  fmt [$$]#,##0
        values: B=961943.9014
[84] A="Total expected cost per successful charity" | J="$"
    B  =B82+((1-B11)/B11)*B83   <- as written in B84  fmt [$$]#,##0
        values: B=3302824.049
[85] A="Total cost per successful charity including app development costs"
    B  =B84+B40+B41   <- as written in B85  fmt [$$]#,##0
        values: B=3659828.585
[86] A="3. NON-CHARITY COSTS"
[87] A="Costs to government" | J="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[88] A="Costs to other charities" | J="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[91] A="Effects per [person]"
[92] A="Key assumptions / data"
[93] A="Mean age COPD patient when hospitalized" | N=""The majority of the patients were in the 71-80 age group with the mean age of the patient being 73.5±2.76 years which was in contrast to the study conducted among patients admitted in the tertiary hospital of Nepal which showed the majority in 60-70 years with mean age (68.19±10.36)"" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9446505/#:~:text=The%20majority%20of%20the%20patients,age%20(68.19%C2%B110.36)."
    B  =AVERAGE(73.5,68.19)   <- as written in B93  fmt #,##0.000
        values: B=70.845
[94] A="One year of doubled consumption to DALYs [fixed]" | J="ratio"
    B  =1/2.3   <- as written in B94  fmt #,##0.000
        values: B=0.4347826087
[96] A="Discount rate, for impacts per person [fixed]" | J="%"
    B  entered values: B=0.014  fmt 0.0%
[98] A="Model for patients to live longer and have better quality of life. We are chosing not to include cost-saving effect to hospitals and patients because we are unsure whether this is just a delay in cost, or a true cost-saving"
[99] A="Adherence rate" | C="Normal" | N="93% of people completed the program for telerehabilitation" | O="https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD013040.pub2/full#CD013040-fig-0006"
    B  entered values: B=0.93  fmt 0.00%
    D:E  entered values: D=0.8, E=0.96  fmt 0%
    K:L  entered values: K=0.88, L=0.88  fmt 0.00
    F:J  EMPTY (no value, no formula)
[100] A="Effect 1: Mortality effect"
[101] A="Mortality rate for COPD 2 years post-exacerbation" | J="count" | O="https://bmcpulmmed.biomedcentral.com/articles/10.1186/s12890-018-0718-1"
    B  entered values: B=0.31  fmt 0.00%
[102] A="Mortality reduction" | C="Normal" | J="e.g. DALYs" | N="In theory this accounts for poor adherence, but there would be an internal validity adjustment for worse adherence when intervention is scaled. Also this is from studies of in-person rehabilitation. But other meta-analysis have shown that telerehabilitation is not inferior https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD013040.pub2/full#CD013040-fig-0006 The follow up times for mortali…" | O="https://bmcpulmmed.biomedcentral.com/articles/10.1186/s12890-018-0718-1"
    B  entered values: B=0.42  fmt 0.0%
    D  =1-0.98   <- as written in D102  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.02
    E  =1-0.35   <- as written in E102  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.65
    K:L  entered values: K=0.335, L=0.335  fmt 0.00
    F:I  EMPTY (no value, no formula)
[103] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | J="% change"
    B  entered values: B=-0.15  fmt 0%
[104] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | J="% change"
    B  entered values: B=-0.2  fmt 0%
[105] A="Discounted mortality effect size" | J="e.g. DALYs"
    B  =B102*(1+B103)*(1+B104)   <- as written in B105  fmt 0.0%
        values: B=0.2856
[106] A="Lives saved per patient treated" | J="count/year"
    B  =B101*B105   <- as written in B106  fmt #,##0.00
        values: B=0.088536
[107] A="DALY benefit from lives saved per patient treated/reached" | N="Mulitplied by DALY weight of saving a 70 year old see standard inputs tab, and discounted by disability weight of moderate COPDAverage life-expectancy of a severe COPD patient post hospitalisation is 6.1 years. +discount on their quality of life having severe COPD." | O="https://pubmed.ncbi.nlm.nih.gov/29605217/"
    B  =B106*6.1*(1-B109)   <- as written in B107  fmt #,##0.00
        values: B=0.3162107508
[108] A="Effect 2: Quality of life effect"
[109] A="Disability weight for Severe COPD" | C="Normal" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5573769/ (appdx table 1)"
    B,K:L  entered values: B=0.4145, K=0.4145, L=0.4145  fmt 0.00
    D:E  entered values: D=0.273, E=0.556  fmt #,##0.00
    F:J  EMPTY (no value, no formula)
[110] A="Disability weight for Moderate COPD" | C="Normal" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5573769/ (appdx table 1)"
    B,K:L  entered values: B=0.2315, K=0.2315, L=0.2315  fmt 0.00
    D:E  entered values: D=0.153, E=0.31  fmt #,##0.00
    F:J  EMPTY (no value, no formula)
[111] A="Change in disability weight from Pulmonary rehabilitation" | N="Based on the fact that patients have clinically relevant improvements in quality of life after PR."
    B  =B109-B110   <- as written in B111  fmt #,##0.00
        values: B=0.183
[112] A="Discount for disability effect" | N="Probably unable to fully help patients go from severe to moderate COPD."
    B  entered values: B=-0.4  fmt 0%
[113] A="QALY benefit from PR Paper 1" | C="Normal" | N="Paper Based in the UK from (2001)" | O="https://thorax.bmj.com/content/56/10/779.long"
    B,K:L  entered values: B=0.03, K=0.03, L=0.03  fmt 0.00
    D:E  entered values: D=0.002, E=0.058  fmt #,##0.000
    F:J  EMPTY (no value, no formula)
[114] A="QALY benefit from PR Paper 2" | N="Based in spain (more recent (2023)" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10697305/"
    B  entered values: B=0.107  fmt 0.00
[115] A="QALY benefit from physical activity paper 3" | N="This paper did a lit review looking at physical activity, but it's obviously not exactly like PR. Perhaps if we have maintenance program this would be kinda comparable" | O="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6339649/"
    B  =0.66   <- as written in B115  fmt 0.00
        values: B=0.66
[116] A="GOLD catagory weight" | N="Both lower internal validity"
    B  entered values: B=0.1  fmt 0%
[117] A="Paper 1 weight" | N="High internal validity but really old paper"
    B  entered values: B=0.3  fmt 0%
[118] A="Paper 2 weight" | N="This is the most recent paper looking with high internal validity for the method, so highest weighting."
    B  entered values: B=0.5  fmt 0%
[119] A="Paper 3 weight" | N="Both lower internal validity"
    B  entered values: B=0.1  fmt 0%
[121] A="Timing of effect"
[122] A="Impact per person per year"
    B  =(B111*(1+B112)*B116)+B113*B117+B114*B118+B115*B119   <- as written in B122  fmt #,##0.00
        values: B=0.13948
[123] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | N="Average life-expectancy of a severe COPD patient post hospitalisation is 6.1 years, I'm halfing the quality of life effect because I assume the patient will not maintain exercises for all those years." | O="https://pubmed.ncbi.nlm.nih.gov/29605217/"
    B  =6.1*0.5   <- as written in B123
        values: B=3.05
[124] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  entered values: B=0
[125] A="Value of impact in year of intervention (discounted), per person"
    B  =IF(B123="ongoing", B122/B$96, B122*((1-(1-B$96)^B123))/(B$96)) *(1-B$96)^(B124)   <- as written in B125  fmt #,##0.00
        values: B=0.4193392168
[127] A="Sum of effects per person reached"
[128] A="Value of impact in year of intervention (discounted), per person" | J="DALYs averted"
    B  =(B125+B107)*B99   <- as written in B128  fmt #,##0.00
        values: B=0.6840614699
[129] A="Percentage of impact that is from mortality reduction"
    B  =B107/B128   <- as written in B129  fmt 0.00%
        values: B=0.4622548772
[130] A="Percentage of impact that is from disability reduction"
    B  =B125/B128   <- as written in B130  fmt 0.00%
        values: B=0.61301394
[131] A="Costs/Disbenefits to beneficiaries" | B="← If no or only negligible put as "0" and justify reasoning. Suggest for most CEAs do one or other. (Note if costs/disbenefits delayed can use "timing of effect" calculations above)"
[132] A="Health disbenefits per beneficiary per year" | J="[DALY]/person/year"
    B  entered values: B=0  fmt [$$]#,##0.00
[133] A="Cost per beneficiary per year [Optional, delete if a DALY/$ CEA]" | J="$/person/year" | N="We have modeled for the charity to reimburse the costs for PR."
    B  entered values: B=0  fmt [$$]#,##0.00
[134] A="Nepal average salary" | N="See other data tables tab"
    B  entered values: B=757.8396  fmt [$$]#,##0
[135] A="Cost as an Income doubling"
    B  =-B133/B134   <- as written in B135  fmt #,##0.00
        values: B=0
[136] A="Value lost per year (in terms of DALYs)"
    B  =B135*B94   <- as written in B136  fmt #,##0.00
        values: B=0
[137] A="Total impact per person per year, in year of intervention (discounted)" | B="← suggest for most CEAs do one or the other"
[138] A="Total net [health/consumption] impact per person per year" | J="[DALY]/person/year"
    B  =B136+B125+B107   <- as written in B138  fmt #,##0.00
        values: B=0.7355499676
[139] A="Effects, reach of intervention"
[140] A="Key assumptions / data"
[141] A="Population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | J="%" | N="Average of next 15 years population growth rate (see other data tables tab)"
    B  entered values: B=0.009073333  fmt 0.00%
[142] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | J="%" | N="The DALY rate increased by 22% from 2010 to 2021 in NEPAL. This is equivalent to a annual compound growth rate of 1.82%." | O="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2021-permalink/0cb8e10c0ba0e6fbbfd058ea7cf8269e"
    B  entered values: B=0.0182  fmt 0.00%
[143] A="Increase in smartphone penetration annual" | N="Smartphone and mobile internet connection adoption is increasing at 1.7%-2.3% globally (GSMA, 2024)."
    B  entered values: B=0.02  fmt 0.00%
[144] A="Effective discount rate, for reach of costs over time"
    B  =B18   <- as written in B144  fmt 0.0%
        values: B=0.04
[145] A="Effective discount rate, for reach of impacts over time"
    B  =B96+B9-(B141+B142)-B143   <- as written in B145  fmt 0.000%
        values: B=-0.01996003303
[147] A="Number of people can reach a year"
[148] A="Number of additional people taking up PR as a result"
[149] A="Population of Nepal" | J="count" | N="See other data table"
    B  entered values: B=30034988  fmt #,##0.00
[150] A="Prevalence in Nepal" | J="% reduction" | O="https://journals.plos.org/globalpublichealth/article?id=10.1371/journal.pgph.0000253"
    B  entered values: B=0.12  fmt 0.00%
[151] A="Prevalence of moderate/severe COPD" | N="Couldn't find specific numbers for nepal so i found this study that had very similar overal prevalence rates, and took a ratio" | O="https://pubmed.ncbi.nlm.nih.gov/10843974/"
    B  =average(3.6%,4.4%,5.2%)   <- as written in B151  fmt 0.00%
        values: B=0.044
[152] A="Number of severe COPD patients" | J="count/year"
    B  =B149*B151   <- as written in B152  fmt #,##0
        values: B=1321539.472
[153] A="Number COPD patients hospitalised per year"
    B  =B152/5   <- as written in B153  fmt #,##0
        values: B=264307.8944
[154] A="Mortality rates of hospitalisation" | C="LogNormal" | N=""Two studies reported mortality rates ranging from 6–20% in patients admitted to hospital with COPD.39,45 Another study reported a 90-day mortality rate of 32% for patients admitted to the hospital with any complication with an accompanying diagnosis of COPD or asthma.53" This is also consistent with wider studies: https://erj.ersjournals.com/content/37/3/508#:~:text=Previous%20studies%20have%20es…" | O="https://journals.sagepub.com/doi/full/10.1177/1479973121994572"
    B  entered values: B=0.1577127401  fmt 0.00%
    D:E  entered values: D=0.06, E=0.32  fmt 0%
    K:L  entered values: K=0.1577127401, L=0.1385640646  fmt 0.00
    F:J  EMPTY (no value, no formula)
[155] A="Number of hospitilisation survivors" | N="This represents the upper bound of people we can serve"
    B  =B153*(1-B154)   <- as written in B155  fmt #,##0.00
        values: B=222623.1721
[156] A="Baseline availability of pulmonary rehabilitation" | N="From a survey of 150 doctors. the percentage of facilities with either pulmonary rehab or immunisation is 40%. I guessed that this would be an overestimate because it'll mostly be immunisation. So I made a guess" | O="https://onlinelibrary.wiley.com/doi/full/10.1111/crj.13468"
    B  entered values: B=0.1  fmt 0.00%
[157] A="% increase in pulmonary rehabilitation uptake" | N="From this seminar, the author of the cochrane paper on telerehabilitation noted that amongst patients who cannot attend in person PR, 50% took up telerehebailitation" | O="https://youtu.be/FhUBq3wLXfU"
    B  =50%   <- as written in B157  fmt 0.00%
        values: B=0.5
[158] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="Normal" | J="% change"
    B,K:L  entered values: B=-0.1, K=-0.1, L=-0.1  fmt 0.00
    D  entered values: D=-0.4  fmt 0%
    E  =20%   <- as written in E158  fmt 0%
        values: E=0.2
    F:I  EMPTY (no value, no formula)
[159] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="Normal" | J="% change"
    B,K:L  entered values: B=-0.1, K=-0.1, L=-0.1  fmt 0.00
    D:E  entered values: D=-0.6, E=0.4  fmt 0%
    F:I  EMPTY (no value, no formula)
[160] A="Discounted effect size in increasing PR uptake" | J="e.g. DALYs"
    B  =B157*(1+B158)*(1+B159)   <- as written in B160  fmt 0.0%
        values: B=0.405
[161] A="% of people with smartphones"
    B  entered values: B=0.05  fmt 0.0%
[162] A="Additional number of people per year using PR because of intervention"
    B  =B155*(1-B156)*B160*B161   <- as written in B162  fmt #,##0.00
        values: B=4057.307312
[163] A="Impact timing and calculations"
[164] A="Period 1 – initial scaling"
[165] A="Impact period 1 begins in year __ [suggest: 0, suggest range 0-2]" | J="Year"
    B  entered values: B=0  fmt #,##0
[166] A="Impact period 1 ends (reaches end costs) in year __ [suggest: 2-8]" | J="Year"
    B  entered values: B=4  fmt #,##0
[167] A="Number of people reached in first year of period 1 [suggest: 0]" | J="People"
    B  entered values: B=0  fmt #,##0
[168] A="Number of people reached per year when at scale" | J="People"
    B  =B162   <- as written in B168  fmt #,##0
        values: B=4057.307312
[169] A="Increase per year"
    B  =(B168-B167)/(B166-B165)   <- as written in B169  fmt #,##0
        values: B=1014.326828
[170] A="Total people reached over period 1, NPV, for costs" [note]
    B  =((B167*((1-(1-B$144)^(B166-B165+1))) + B169*((1-(1-B$144)^(B166-B165+1))/(B$144)-1-((B166-B165+1)-1)*(1-B$144)^(B166-B165+1))) /(B$144)) *(1-B$144)^(B165-1)   <- as written in B170  fmt #,##0
        values: B=9355.890994
[171] A="Total people reached over period 1, NPV, for impacts" [note]
    B  =((B167*((1-(1-B$145)^(B166-B165+1))) + B169*((1-(1-B$145)^(B166-B165+1))/(B$145)-1-((B166-B165+1)-1)*(1-B$145)^(B166-B165+1))) /(B$145)) *(1-B$145)^(B165-1)   <- as written in B171  fmt #,##0
        values: B=10554.28215
[172] A="Period 2 – running at scale"
[173] A="Impact period 2 begins on year ___ [previous period end +1]" | J="Year"
    B  =B166+1   <- as written in B173  fmt #,##0
        values: B=5
[174] A="Impact period 2 ends on year ___ OR "ongoing" [suggest: 15]" | J="Year"
    B  entered values: B=10
[175] A="Annual number of people reached in period 2" | J="People"
    B  =B168   <- as written in B175  fmt #,##0
        values: B=4057.307312
[176] A="Total people reached over period 2, NPV, for costs" [note] | J="People"
    B  =IF(B174="ongoing", B175/B$144, B175*((1-(1-B$144)^B174))/(B$144)) - B175*((1-(1-B$144)^(B173-1)))/(B$144)   <- as written in B176  fmt #,##0
        values: B=18715.74233
[177] A="Total people reached over period 2, NPV, for impacts" [note] | J="People"
    B  =IF(B174="ongoing", B175/B$145, B175*((1-(1-B$145)^B174))/(B$145)) - B175*((1-(1-B$145)^(B173-1)))/(B$145)   <- as written in B177  fmt #,##0
        values: B=27696.63505
[179] A="Total reach"
[180] A="Total people reached, NPV, for costs" [note] | J="People"
    B  =B176+B170   <- as written in B180  fmt #,##0
        values: B=28071.63332
[181] A="Total people reached, NPV, for impacts" [note]
    B  =B177+B171   <- as written in B181  fmt #,##0
        values: B=38250.91719
[184] A="Results"
[186] A="[DALY/$/impact] per person reached per year" | J="[DALY]/person/year"
    B  =B138   <- as written in B186  fmt #,##0
        values: B=0.7355499676
[188] A="Charity costs-effectiveness when at scale (not discounting)"
[189] A="Number of people reached per year when at scale" | J="People/year"
    B  =B175   <- as written in B189  fmt #,##0
        values: B=4057.307312
[190] A="[DALY,$,impact] per year when at scale" | J="[DALY]/year"
    B  =B189*B186   <- as written in B190  fmt #,##0
        values: B=2984.352262
[191] A="Cost per year when at scale (charity costs only)" | J="$/year"
    B  =B189*B77+B36   <- as written in B191  fmt [$$]#,##0
        values: B=467378.0845
[192] A="Cost effectiveness per year when at scale ($/DALY)" | J="$/[DALY]"
    B  =B191/B190   <- as written in B192  fmt [$$]#,##0
        values: B=156.6095566
[193] A="Cost effectiveness per year when at scale (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B192)   <- as written in B193  fmt #,##0.00
        values: B=6.385306375
[195] A="Charity costs-effectiveness (Including one-off app development cost)"
[196] A="Number of people reached total, NPV"
    B  =B$181   <- as written in B196  fmt #,##0
        values: B=38250.91719
[197] A="DALY total, NPV"
    B  =B$186*B196   <- as written in B197  fmt #,##0
        values: B=28135.4609
[198] A="Cost total, NPV"
    B  =B$85   <- as written in B198  fmt [$$]#,##0
        values: B=3659828.585
[199] A="Cost effectiveness ($/DALY)"
    B  =B198/B197   <- as written in B199  fmt [$$]#,##0
        values: B=130.0788566
[200] A="Cost effectiveness (DALY/$1000)"
    B  =1000*(1/B199)   <- as written in B200  fmt #,##0.00
        values: B=7.687644449
[201] A="Charity costs-effectiveness"
[202] A="Number of people reached total, NPV" | J="People"
    B  =B$181   <- as written in B202  fmt #,##0
        values: B=38250.91719
[203] A="DALY total, NPV" | J="[DALY]"
    B  =B$186*B202   <- as written in B203  fmt #,##0
        values: B=28135.4609
[204] A="Cost total, NPV" | J="$"
    B  =B$84   <- as written in B204  fmt [$$]#,##0
        values: B=3302824.049
[205] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B204/B203   <- as written in B205  fmt [$$]#,##0
        values: B=117.3900815
[206] A="Cost effectiveness (DALY/$1000)" | C="output" | J="[DALY]/$1000"
    B  =1000*(1/B205)   <- as written in B206  fmt #,##0.00
        values: B=8.518607255
[207]
    B  ="Use this box ''B"&CELL("row",B206)&"'' ↑ for Dagger"   <- as written in B207
        values: B=Use this box ''B206'' ↑ for Dagger
[210] A="Charity costs in case where charity is successful"
[211] A="Number of people reached total, NPV" | J="People"
    B  =B$181   <- as written in B211  fmt #,##0
        values: B=38250.91719
[212] A="[DALY/$/impact] total, NPV" | J="[DALY]"
    B  =B$186*B211   <- as written in B212  fmt #,##0
        values: B=28135.4609
[213] A="Cost total of a single successful charity, NPV" | J="$"
    B  =B$82   <- as written in B213  fmt [$$]#,##0
        values: B=3195941.393
[214] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B213/B212   <- as written in B214  fmt [$$]#,##0
        values: B=113.5912223
[215] A="Cost effectiveness (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B214)   <- as written in B215  fmt #,##0.00
        values: B=8.803497137
[218] A="Charity costs ignoring counterfactuals"
[219] A="Number of people reached total, NPV" | J="People"
    B  =B$180   <- as written in B219  fmt #,##0
        values: B=28071.63332
[220] A="[DALY/$/impact] total, NPV" | J="[DALY]"
    B  =B$186*B219   <- as written in B220  fmt #,##0
        values: B=20648.08898
[221] A="Cost total of a single successful charity, NPV" | J="$"
    B  =B$84   <- as written in B221  fmt [$$]#,##0
        values: B=3302824.049
[222] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B221/B220   <- as written in B222  fmt [$$]#,##0
        values: B=159.9578562
[223] A="Cost effectiveness (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B222)   <- as written in B223  fmt [$$]#,##0
        values: B=6.251646674
[226] A="Charity costs and government costs"
[227] A="Cost-effectiveness, total costs (DALYs/$1000)"
    B  =1/B226*1000   <- as written in B227  fmt #,##0.00
        values: B=#DIV/0!
```
