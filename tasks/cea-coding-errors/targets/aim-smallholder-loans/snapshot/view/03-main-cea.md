# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
    A  ="CEA: "&B380&" USD/consumption doubling"   <- as written in A1
        values: A=CEA: 12.1399903887537 USD/consumption do…
[2] A="Description of intervention"
[3] A="Organization that increases access to asset-collateralized loans for smallholder dairy farmers." | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
[4] A="Geographic focus:" [note] | B="Kenya" | I="0. This is very optional." [note]
[5] A="Beneficiary – this CEA models the costs effect and reach per:" [note] | B="household" | I="1. Add your best guess 90% confidence intervals." [note]
[6] A="Impact – this CEA models the impact in terms of:" | B="Consumption doublings" | I="2. Nice but not required if midpoint equals Column B." [note]
[7] I="3. Column K should match formulas in Column B." [note]
[8] I="4. Compare assumptions between spreadsheets." [note]
[9] A="Basic parameters"
[11] A="PARAMETERS USED IN MULTIPLE SECTIONS"
[12] A="Cost of a water tank (incl. delivery)" | C="KSH" | D="In the original study, the price was Ksh24,000. However, water tanks appear to be pricier now (Ksh34,000-38,000 for 5000L)." | E="Jack et al. (2023)"
    B  =AVERAGE(34000,38000)   <- as written in B12  fmt [$Ksh]#,##0
        values: B=36000
[13] A="Payback rate" | C="%" | D="What percentage of farmers pay back the ACL?" | E="Jack et al. (2023)"
    B  =1-0.007   <- as written in B13  fmt 0.0%
        values: B=0.993
[14] A="Asset-collateralization rate" | C="%" | D="To what extent is the asset the collateral of the loan itself? Think of this as the percentage of the loan for which no deposit is needed." | E="Jack et al. (2023)"
    B  entered values: B=0.96  fmt 0.0%
[15] A="Eligible farmers served per SACCO" | C="farmers" | D="For now assumed to be the same as in the Nyala study, Jack et al. (2023). For scaling up, interviewee A. Salomon indicated that focusing on larger SACCOs would be more cost-effective." | E="Jack et al. (2023)"
    B  entered values: B=5300  fmt #,##0
[16] A="KSH to USD conversion rate" | C="USD/KSH" | D="How many dollars equals 1 KSH?" | E="Google Finance, 5/12/2024"
    B  entered values: B=0.00772
[18] A="Costs of intervention"
[20] A="1. FIXED COSTS"
[21] A="Fixed costs in [first] year [Suggest: $130,000]" | C="$" | D="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k" | E="-"
    B,I  entered values: B=130000, I=60000  fmt [$$]#,##0
    J  =IF(I21="","", B21+(B21-I21))   <- as written in J21  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=200000
    K  =IF(($J21-$I21)=0,B21, NORMINV(rand(), AVERAGE($B21,(I21+J21)/2), (($J21-$I21)/(1.96*2))))   <- as written in K21  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=127376.1927
    L  =(I21+J21)/2   <- as written in L21  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=130000
    F:H  EMPTY (no value, no formula)
[22] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$" | D="Fixed for all AIM CEAs" | E="-"
    B,I  entered values: B=280000, I=120000  fmt [$$]#,##0
    J  =IF(I22="","", B22+(B22-I22))   <- as written in J22  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=440000
    K  =IF(($J22-$I22)=0,B22, NORMINV(rand(), AVERAGE($B22,(I22+J22)/2), (($J22-$I22)/(1.96*2))))   <- as written in K22  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=293062.2241
    L  =(I22+J22)/2   <- as written in L22  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=280000
    F:H  EMPTY (no value, no formula)
[23] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | C="$"
    B,I  entered values: B=0, I=0  fmt [$$]#,##0
    J  =IF(I23="","", B23+(B23-I23))   <- as written in J23  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=0
    K  =IF(($J23-$I23)=0,B23, NORMINV(rand(), AVERAGE($B23,(I23+J23)/2), (($J23-$I23)/(1.96*2))))   <- as written in K23  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=0
    L  =(I23+J23)/2   <- as written in L23  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
    D:H  EMPTY (no value, no formula)
[25] A="2. VARIABLE CHARITY COSTS"
[26] A="2.1. Salaries for working with farmers"
[27] A="Net salary of local charity worker per year" | C="$" | D="KES 48K - KES 52K per month according to Glassdoor." | E="Salary: Public Sector And Ngo Consulting in Nairobi, Kenya 2024 | Glassdoor Exchange rate from Google Finance, 04/12/2024"
    B  =50000*12*B16   <- as written in B27  fmt [$$]#,##0
        values: B=4632
[28] A="Costs of travel per local charity worker per year" | C="$" | D="Best guess" | E="-"
    B  entered values: B=500  fmt [$$]#,##0
[29] A="Total costs per worker per year" | C="$" | D="Calculation" | E="-"
    B  =B27+B28   <- as written in B29  fmt [$$]#,##0
        values: B=5132
[30] A="How many days does someone in Kenya work per year" | C="days" | D="Number of weekdays, -12 public holidays and 2 weeks PTO" | E="Holidays: Public Holidays – The Kenya Consulate"
    B  =365*(5/7)-12-10   <- as written in B30  fmt #,##0
        values: B=238.7142857
[31] A="Total cost per worker per day" | C="$" | D="Calculation" | E="-"
    B  =B29/B30   <- as written in B31  fmt [$$]#,##0
        values: B=21.49850389
[32] A="Time required to organise a workshop" | C="days" | D="Best guess of ~2 workshops per week" | E="-"
    B  entered values: B=2.5  fmt #,##0
[33] A="Cost per workshop" | C="$" | D="Calculation" | E="-"
    B  =B32*B31   <- as written in B33  fmt "$"#,##0
        values: B=53.74625972
[34] A="Number of attendees per workshop" | C="farmers" | D="Best guess" | E="-"
    B  entered values: B=15  fmt #,##0
[35] A="Workshop cost per farmer" | C="$" | D="Calculation" | E="-"
    B  =B33/B34   <- as written in B35  fmt "$"#,##0.00
        values: B=3.583083982
[36] A="Loan take-up rate" | C="%" | D="Note: take-up rate depends on collateralization rate. Changing the collateralization rate should affect the take-up rate. See paper for take-up rates for different loan types." | E="Jack et al. (2023)"
    B  entered values: B=0.443  fmt 0.0%
[37] A="Gross cost per loan take-up" | C="$" | D="Calculation" | E="-"
    B  =B35/B36   <- as written in B37  fmt "$"#,##0.00
        values: B=8.088225692
[38] A="Proportion of workshop costs paid by the charity (v. SACCO)" | C="%" | D="Conservative estimate - in the end the SACCO has a vested interest in getting new clients so the actual number might be lower." | E="guess"
    B  entered values: B=0.75  fmt 0%
[39] A="Net cost per loan take-up" | D="Calculation" | E="-"
    B  =B37*B38   <- as written in B39  (pattern 1 of 5 in this row)  fmt [$$]#,##0.00
        values: B=6.066169269
    C  ="$/"&$B$5   <- as written in C39  (pattern 2 of 5 in this row)
        values: C=$/household
    J  =IF(I39="","", B39+(B39-I39))   <- as written in J39  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J39-$I39)=0,B39, NORMINV(rand(), AVERAGE($B39,(I39+J39)/2), (($J39-$I39)/(1.96*2))))   <- as written in K39  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=6.066169269
    L  =(I39+J39)/2   <- as written in L39  (pattern 5 of 5 in this row)  fmt [$$]#,##0
        values: L=0
    F:I  EMPTY (no value, no formula)
[40] D="Calculation" | E="-"
    A  ="Total cost per loan"   <- as written in A40  (pattern 1 of 5 in this row)
        values: A=Total cost per loan
    B  =B39   <- as written in B40  (pattern 2 of 5 in this row)  fmt [$$]#,##0.00
        values: B=6.066169269
    C  ="$/"&$B$5   <- as written in C40  (pattern 3 of 5 in this row)
        values: C=$/household
    K  =K39+IF(#REF!="",0,#REF!/#REF!)   <- as written in K40  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=#REF!
    L  =(I40+J40)/2   <- as written in L40  (pattern 5 of 5 in this row)
        values: L=0
    F:J  EMPTY (no value, no formula)
[42] A="Note: costs to government (or other charities) are captured in the section below (not here)"
[44] A="2.2. Salaries for working with SACCOs"
[45] A="Salary of a technical assistant for SACCOs per month" | C="$" | D="High-end estimate of a financial analyst salary in Kenya. Conservatively assuming that this is other staff than the core staff, whose costs are fixed." | E="https://www.salaryexplorer.com/average-salary-wage-comparison-kenya-financial-analyst-c111j1013"
    B  =299000*KSHtoUSD   <- as written in B45  fmt [$$]#,##0
        values: B=2308.28
[46] A="Number of years of work per SACCO" | C="years" | D="Based on educated guess by interviewee "about one year, max two years"" | E="Expert interviews"
    B  entered values: B=1.5  fmt #,##0.0
[47] A="Number of people per technical assistance team" | C="people" | D="Based on educated guess by interviewee" | E="Expert interviews"
    B  entered values: B=2  fmt #,##0.00
[48] A="Average number of SACCO collaborations per team" | C="SACCOs" | D="Based on educated guess by interviewee" | E="Expert interviews"
    B  entered values: B=8  fmt #,##0.00
[49] A="Total technical assistance cost per SACCO" | C="$" | D="Calculation" | E="-"
    B  =((B45*12)*B46*B47)/8   <- as written in B49  fmt [$$]#,##0
        values: B=10387.26
[50] A="Technical assistance costs per loan" | C="$" | D="Calculation" | E="-"
    B  =B49/(B15*B36)   <- as written in B50  fmt "$"#,##0.00
        values: B=4.424064057
[52] A="Note: Getting larger financial institutions on-board is likely a task for the core team, hence it's part of the fixed costs."
[54] A="2.3. Default insurance"
[55] A="Percentage of loans to which default insurance applies" | C="%" | D="Best guess. This would only be for the loans when the charity is still giving technical assistance. Anyway, the model is not very sensitive to this assumption, so the guess doesn't really matter all that much." | E="-"
    B  entered values: B=0.25  fmt 0%
[56] A="Charity contribution to default costs" | C="%" | D="Best guess. Depends on the negotiation between charity and SACCO" | E="-"
    B  entered values: B=0.5  fmt 0%
[57] A="Expected costs of default rate insurance provision per loan" | C="KSH" | D="For every loan signed up, what is the expected value of the de-risking the charity provides to SACCOs?" | E="-"
    B  =B12*(1-B13)*B14*B55*B56   <- as written in B57  fmt [$Ksh]#,##0.00
        values: B=30.24
[58] A="Expected costs of default rate insurance provision per loan" | C="USD" | D="Same as above but converted to USD." | E="-"
    B  =B57*B16   <- as written in B58  fmt "$"#,##0.00
        values: B=0.2334528
[60] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[61] A="Total fixed costs when at scale" | C="$" | D="Calculation" | E="-"
    B,K  =B22   <- as written in B61  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=280000, K=293062.2241
    L  =(I61+J61)/2   <- as written in L61  (pattern 2 of 2 in this row)
        values: L=0
    F:J  EMPTY (no value, no formula)
[62] C="$" | D="Calculation" | E="-"
    A  ="Total variable cost per "&$B$5   <- as written in A62  (pattern 1 of 4 in this row)
        values: A=Total variable cost per household
    B  =B40+B50+B58   <- as written in B62  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: B=10.72368613
    K  =K40   <- as written in K62  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=#REF!
    L  =(I62+J62)/2   <- as written in L62  (pattern 4 of 4 in this row)
        values: L=0
    F:J  EMPTY (no value, no formula)
[65]
    A  ="Effects per "&$B$5   <- as written in A65
        values: A=Effects per household
[66] A="Key assumptions / data"
[67] A="One year of doubled consumption to DALYs [fixed]" | C="ratio" | D="Held constant across CEAs" | E="-"
    B  =1/2.5   <- as written in B67  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.4
    I  entered values: I=0.1  fmt #,##0.000
    J  =IF(I67="","", B67+(B67-I67))   <- as written in J67  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: J=0.7
    K  =IF(($J67-$I67)=0,B67, NORMINV(rand(), AVERAGE($B67,(I67+J67)/2), (($J67-$I67)/(1.96*2))))   <- as written in K67  (pattern 3 of 4 in this row)  fmt 0.000
        values: K=0.3818483046
    L  =(I67+J67)/2   <- as written in L67  (pattern 4 of 4 in this row)
        values: L=0.4
    F:H  EMPTY (no value, no formula)
[68] A="Discount rate for income effects" | C="% discounted" | D="Held constant across CEAs" | E="-"
    B,I  entered values: B=0.04, I=0.01  fmt 0.0%
    J  =IF(I68="","", B68+(B68-I68))   <- as written in J68  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.07
    K  =IF(($J68-$I68)=0,B68, NORMINV(rand(), AVERAGE($B68,(I68+J68)/2), (($J68-$I68)/(1.96*2))))   <- as written in K68  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.03305956411
    L  =(I68+J68)/2   <- as written in L68  (pattern 3 of 3 in this row)
        values: L=0.04
    F:H  EMPTY (no value, no formula)
[69] A="Discount rate for health effects" | C="% discounted" | D="Held constant across CEAs" | E="-"
    B  entered values: B=0.014  fmt 0.0%
[71] A="Income effect"
[72] A="What does the income situation of a farmer look like?"
[73] A="Maximum milk sale effect" | C="%" | D="This is not a good point estimate, but because of the way the text is written it makes it easy to calculate the pre-intervention income situation of a typical farmer. This esimate is not used as the effect of the intervention but only to compare milk sales gains to the total pre-intervention income." | E="Jack et al. (2023) p 3177"
    B  entered values: B=0.67  fmt 0%
[74] A="Associated monthly revenue increase from maximum milk sale effect" | C="Ksh" | D="This is not a good point estimate, but because of the way the text is written it makes it easy to calculate the pre-intervention income situation of a typical farmer. This esimate is not used as the effect of the intervention but only to compare milk sales gains to the total pre-intervention income." | E="Jack et al. (2023) p 3177"
    B  entered values: B=2970  fmt [$Ksh]#,##0.00
[75] A="This increase is associated with a consumption increase of..." | C="%" | E="Jack et al. (2023) p 3177"
    B  entered values: B=0.3  fmt 0%
[76] A="Pre-intervention monthly household consumption" | C="Ksh" | D="Calculation. Based on the text, farmers consumption exceeds milk sales revenue, which implies that they have other sources of income." | E="-"
    B  =B74/B75   <- as written in B76  fmt [$Ksh]#,##0.00
        values: B=9900
[77] A="Initial milk-related income" | C="Ksh" | D="Calculation" | E="-"
    B  =B74/B73   <- as written in B77  fmt [$Ksh]#,##0.00
        values: B=4432.835821
[78] A="Initial non-milk related income" | C="Ksh" | D="Calculation" | E="-"
    B  =B76-B77   <- as written in B78  fmt [$Ksh]#,##0.00
        values: B=5467.164179
[80] A="Effects of intention-to-treat on milk production"
[81] A="Note: the cited study (Jack et al., 2023) reports its regression as an intention-to-treat effect rather than a treatment effect. These numbers compare the outcome variables for the group that was offered ACLs (any %) to the group that was offered 100% cash-collateralized loans. The actual effect of the treatment (loan) is higher and this is accounted for in the last section of the income effect."
[82] A="Relative increase in milk sales" | C="%" | D="We have taken a conservative estimate of the sales effect magnitude (lower end estimate of the cited range). Note that multiple estimates are cited in the paper, though, and model is quite sensitive to this input." | E="Jack et al. (2023), p. 3177"
    B  entered values: B=0.15  fmt 0.00%
[83] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change" | D="Downwards adjustment due to low robustness of the results." | E="-"
    B  entered values: B=-0.25  fmt 0%
[84] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change" | D="Downwards adjustment because the experiment from the cited paper is more than 10 years ago." | E="-"
    B  entered values: B=-0.2  fmt 0%
[85] A="Discounted relative increase in milk sales" | C="%" | D="Calculation" | E="-"
    B  =B82*(1+B83)*(1+B84)   <- as written in B85  fmt 0.0%
        values: B=0.09
[86] A="Absolute monthly increase in milk sales" | C="KSH/month" | D="Calculation" | E="-"
    B  =B77*B85   <- as written in B86  fmt [$Ksh]#,##0.00
        values: B=398.9552239
[88] A="Negative income effect of loan repayment"
[89] A="Cost of the water tank" | C="Ksh" | D="NB Abraham Saloman said that in Kenya the cost of the water tank is now 34,000-38,000"
    B  =B12   <- as written in B89  fmt [$Ksh]#,##0
        values: B=36000
[90] A="One-off costs of installation (assumed to be paid by the farmer during installation)" | C="KSH" | E="Jack et al. (2023), p. 3161"
    B  entered values: B=3400  fmt [$Ksh]#,##0
[91] A="Repayment period (months)" | C="months" | D="Taken from original study" | E="Jack et al. (2023)"
    B  entered values: B=24  fmt #,##0
[92] A="Average principal payment per month" | C="KSH" | D="Taken from original study" | E="Jack et al. (2023)"
    B  =B89/B91   <- as written in B92  fmt [$Ksh]#,##0
        values: B=1500
[93] A="Monthly interest rate on declining balance" | C="%" | D="Taken from original study" | E="Jack et al. (2023)"
    B  entered values: B=0.01  fmt 0.00%
[94] A="Total interest" | C="KSH" | D="Calculation. See per-month farm economics tab" | E="Per-month farm economics tab"
    B  ='Per-month farm economics'!F364   <- as written in B94  fmt [$Ksh]#,##0
        values: B=4500
[95] A="Total payments" | C="KSH" | D="Calculation. See per-month farm economics tab" | E="Per-month farm economics tab"
    B  ='Per-month farm economics'!J364   <- as written in B95  fmt [$Ksh]#,##0
        values: B=43900
[96] A="Total discounted payments" | C="KSH" | D="Calculation. See per-month farm economics tab" | E="Per-month farm economics tab"
    B  ='Per-month farm economics'!N364   <- as written in B96  fmt [$Ksh]#,##0
        values: B=42444.965
[98] A="Net effect of milk sales increase and loan repayment"
[99] A="Monthly income doublings in 30 years" | C="income doublings" | D="Calculation. See per-month farm economics tab" | E="Per-month farm economics tab"
    B  ='Per-month farm economics'!X364   <- as written in B99  fmt #,##0.00
        values: B=13.57660802
[100] A="NPV of monthly income doublings in 30 years" | C="income doublings" | D="Calculation" | E="-"
    B  ='Per-month farm economics'!Y364   <- as written in B100  fmt #,##0.00
        values: B=5.257955266
[101] A="NPV of annual income doublings in 30 years" | C="income doublings" | D="Calculation" | E="-"
    B  =B100/12   <- as written in B101  fmt #,##0.00
        values: B=0.4381629389
[103] A="Resource sharing-adjusted net effect"
[104] A="NPV of monthly income doublings in 30 years, household-size adjusted" | C="income doublings" | D="Calculation. See per-month farm economics tab" | E="Per-month farm economics tab"
    B  ='Per-month farm economics'!AC364   <- as written in B104  fmt #,##0.00
        values: B=11.13449288
[105] A="NPV of yearly income doublings in 30 years, household-size adjusted" | C="income doublings" | D="Calculation" | E="-"
    B  =B104/12   <- as written in B105  fmt #,##0.00
        values: B=0.9278744063
[106] A="Income doublings for the whole household" | C="income doublings" | D="Calculation" | E="-"
    B  =B105   <- as written in B106  fmt #,##0.00
        values: B=0.9278744063
[108] A="Conversion from Intention-To-Treat (ITT) to Local Average Treatment Effect (LATE)"
[109]
    A  =A81   <- as written in A109
        values: A=Note: the cited study (Jack et al., 2023…
[110] A="Intention-to-treat effect" | C="income doublings/intended treatment"
    B  =B106   <- as written in B110  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.9278744063
    K  =#REF!   <- as written in K110  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I110+J110)/2   <- as written in L110  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[111] A="Average take-up rate in control group" | C="%" | E="Jack et al. (2023), p. 3155"
    B  entered values: B=0.024  fmt 0.0%
[112] A="Average take-up rate in treatment group" | C="%" | D="This is the take-up rate for the 96% asset-collateralized loan, which is highest out of all groups. The treatment group from the study also includes loans with guarantors and partial deposits, which have lower take-up rates. We can therefore expect the effect of the loan to be even larger." | E="Jack et al. (2023), p. 3163"
    B  =B36   <- as written in B112  fmt 0.0%
        values: B=0.443
[113] A="Local Average Treatment Effect (LATE/CACE), assuming loan take-up was independent of income." | C="income doublings" | D="Note: the assumption likely doesn't hold, but since we expect poorer farmers to be more likely to take up asset-collateralized loans, this assumption is a conservative estimate."
    B  =B110/(B112-B111)   <- as written in B113  fmt 0.000
        values: B=2.21449739
[115] A="Interim result"
[116] A="Income effect per household (that takes up the loan due to the intervention)" | C="income doublings" | D="Calculation" | E="-"
    B  =B113   <- as written in B116  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=2.21449739
    K  =#REF!   <- as written in K116  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I116+J116)/2   <- as written in L116  (pattern 3 of 3 in this row)
        values: L=0
    F:J  EMPTY (no value, no formula)
[118] A="Clean water effect"
[119] C="DALYs" | D="Best guess - No good data available, and no evidence that water tank water is of superior quality to the alternative. Not included in formulae because of water benefits are not measured as consumption doublings." | E="-"
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A119  (pattern 1 of 2 in this row)
        values: A=Value of impact in year of intervention …
    B  entered values: B=0  fmt #,##0
    L  =(I119+J119)/2   <- as written in L119  (pattern 2 of 2 in this row)
        values: L=0
    F:K  EMPTY (no value, no formula)
[121] A="Effect on girl's education"
[122] A="Should girl's education effects be included in the CEA?" | D="By default, the CEA does not include effects on girls' education because of uncertain estimates. The effect - compared to the income effect - is quite small. Change the switch to ☑ to include a BOTEC of the education effect. Expand cells below to see calculation."
    B  entered values: B=FALSE  fmt #,##0
[123] A="Expand cells below to see modelling of girls' education effects."
[124] A="Girls enrollment rate before intention-to-treat" | C="%" | D="Included for context, not used in calculation." | E="Jack et al. (2023) control mean"
    B  entered values: B=0.975  fmt 0.00%
    L  =(I124+J124)/2   <- as written in L124
        values: L=0
[125] A="Girls enrollment rate increase" | C="%" | D="Taken from original study" | E="Jack et al. (2023)" | F="We should apply some kind of internal and external validity adjustments to this - in the report they say " The impact on girls’ schooling is only significant in the difference in differences specification, but not in the levels specification. We acknowledge that, as we test for effects on a variety of outcomes, the girls’ enrollment effect should be interpreted with caution."" | G="Solved by excluding education from CEA. Note that there is already a validity adjustement for 'additional years of schooling' which should capture the validity adjustments of this 2 pct.pts estimate."
    B  entered values: B=0.02  fmt 0.00%
[126] A="Girls enrollment rate after intention-to-treat" | C="%" | D="Calculation. Included for context, not used in overall impact calculation." | E="-"
    B  =B124+B125   <- as written in B126  fmt 0.00%
        values: B=0.995
[127] A="Household size" | C="people/household" | D="Average rural household size from latest census (2022). Provided for info - more precise calculation per-year in backend." | E="Tab: Household size extrapolation" | F="I wonder whether we should use a future household size here? Not sure" | G="Improved by arbitrarily using the 1945 forecast. Can be improved by using a similar per-year approach as the income effect."
    B  ='Household size extrapolation'!G79   <- as written in B127  fmt #,##0.00
        values: B=3.523932373
[128] A="Number of girls per household" | C="girls/household" | D="Calculation which is the average household size, minus two parents, divided by two because approximately half of the children will be boys. There is only an effect on girl enrollment." | E="-"
    B  =(B127-2)/2   <- as written in B128  fmt #,##0.000
        values: B=0.7619661867
[129] A="Number of increased girl school enrollments per household" | C="enrollments/household" | D="Calculation" | E="-"
    B  =B128*B125   <- as written in B129  fmt #,##0.000
        values: B=0.01523932373
[130] A="School entry age" | C="years" | D="Best guess" | E="-" | F="Are these your best guesses or is there a source? I have currently coded them as if they are a best guess but I'm not sure" | G="Best guess based on official entry/exit age."
    B  entered values: B=5  fmt #,##0
[131] A="School exit age" | C="years" | D="Best guess" | E="-" | F="Are these your best guesses or is there a source? I have currently coded them as if they are a best guess but I'm not sure I would guess that most girls don't stay in education this late (and we can find a source for average years of schooling), or do we expect this intervention to have some attendance effects?" | G="Best guess based on official entry/exit age."
    B  entered values: B=16  fmt #,##0
[132] A="Mean age of school-eligible child" | C="years" | D="Calculation" | E="-"
    B  =(B130+B131)/2   <- as written in B132  fmt #,##0.0
        values: B=10.5
[133] A="Additional years of schooling per new enrollment" | C="years" | D="Calculation" | E="-" | F="<- Think we should just use the average years of schooling for girls instead of doing this estimate based on your current (best guess?) numbers (though 5.5 is probably close)" | G="Yes, this is an overestimate. If girl's education should be included then this is an overestimate that needs to be fixed."
    B  =B131-B132   <- as written in B133  fmt #,##0.0
        values: B=5.5
[134] A="Downwards adjustment for kids that don't finish school" [note] | C="% change" | F="I feel like you could get sources for this?"
    B  entered values: B=-0.3  fmt 0%
[135] A="Downwards adjustment for kids that would've attended anyways" [note] | C="% change" | F="I feel like you could get sources for this?"
    B  entered values: B=-0.1  fmt 0%
[136] A="Discounted additional years of schooling per new enrollment" | C="years" | D="Calculation" | E="-"
    B  =B133*(1+B134)*(1+B135)   <- as written in B136  fmt #,##0.00
        values: B=3.465
[137] A="Private return to education per year" | C="%" | D="Average between primary and secondary school return to education in LICs" | E="Psacharopoulos, G., & Patrinos, H. A. (2018). Returns to investment in education: a decennial review of the global literature. Education Economics, 26(5), 445–458. doi:10.1080/09645292.2018.1484426" | F="<- I would suggest using an average of 9.3% and 10.5% here (from the same study)" | G="✅"
    B  =AVERAGE(9.3%,10.5%)   <- as written in B137  fmt 0.00%
        values: B=0.099
[138] A="Return to education per enrollment" | C="%" | D="Calculation" | E="-"
    B  =(1+B137)^B136-1   <- as written in B138  fmt 0.00%
        values: B=0.3869378624
[139] A="Income doubling per enrollment" | C="income doublings" | D="Calculation" | E="-" | F="SZ: not every girl does paid work after school. Check if this is included in the private returns already. VC: Agree that this needs to be accounted for (I don't think it currently is in the paper)" | G="SZ: From the 1995 methods paper: "When the sample is split by gender, typically the returns to female education are higher than those for males. It should be remembered that such calculations are based on the observed wages of women who are working in the labor market." If included, a downwards adjustment will be needed to apply this benefit only to those women who take part in a paid labor market…"
    B  =log((1+B138),2)   <- as written in B139  fmt #,##0.00
        values: B=0.4719031535
[141] A="Timing of effect"
[142] A="Retirement age" | C="years" | D="Retirement age in Kenya" | E="https://src.go.ke/2023/05/24/understanding-retirement-benefits-in-the-public-service/"
    B  entered values: B=60  fmt #,##0.0
[143] A="Number of years of work" | C="years" | D="Calculation" | E="-"
    B  =B142-B131   <- as written in B143  fmt #,##0
        values: B=44
[144] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | C="years" | D="Calculation" | E="-"
    B  =B143   <- as written in B144  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=44
    J  =IF(I144="","", B144+(B144-I144))   <- as written in J144  (pattern 2 of 4 in this row)
        values: J=
    K  =IF(($J144-$I144)=0,B144, NORMINV(rand(), AVERAGE($B144,(I144+J144)/2), (($J144-$I144)/(1.96*2))))   <- as written in K144  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=44
    L  =(I144+J144)/2   <- as written in L144  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[145] A="Delay on impact starting from intervention date [Suggest: 0]" | C="years" | D="Calculation" | E="-"
    B  =B131-B132   <- as written in B145  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=5.5
    J  =IF(I145="","", B145+(B145-I145))   <- as written in J145  (pattern 2 of 4 in this row)
        values: J=
    K  =IF(($J145-$I145)=0,B145, NORMINV(rand(), AVERAGE($B145,(I145+J145)/2), (($J145-$I145)/(1.96*2))))   <- as written in K145  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=5.5
    L  =(I145+J145)/2   <- as written in L145  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[146] A="Value of impact in year of intervention (discounted), per girl sent to school" | C="consumption doublings" | D="Calculation" | E="-"
    B  =IF(B144="ongoing", B139/B$68, B139*((1-(1-B$68)^B144))/(B$68)) *(1-B$68)^(B145)   <- as written in B146  (pattern 1 of 3 in this row)  fmt #,##0.000
        values: B=7.861136047
    K  =IF(K144="ongoing", K132/K$63, K132*((1-(1-K$63)^K144))/(K$63)) *(1-K$63)^(K145)   <- as written in K146  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#DIV/0!
    L  =(I146+J146)/2   <- as written in L146  (pattern 3 of 3 in this row)
        values: L=0
    F:J  EMPTY (no value, no formula)
[147] A="Value of impact in year of intervention (discounted), per loan" | C="consumption doublings" | D="Calculation" | E="-"
    B  =B146*B129   <- as written in B147  fmt #,##0.000
        values: B=0.1197983971
[148] A="Value of impact in year of intervention (discounted), per loan. (Depends on switch.)" | C="consumption doublings" | D="Calculation"
    B  =B147*B122   <- as written in B148  fmt #,##0.000
        values: B=0
[150] A="Conversion from Intention-To-Treat (ITT) to Local Average Treatment Effect (LATE)"
[151]
    A  =A81   <- as written in A151
        values: A=Note: the cited study (Jack et al., 2023…
[152] A="Intention-to-treat effect" | C="consumption doublings/intended treatment"
    B  =B148   <- as written in B152  (pattern 1 of 3 in this row)  fmt #,##0.000
        values: B=0
    K  =#REF!   <- as written in K152  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I152+J152)/2   <- as written in L152  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[153] A="Average take-up rate in control group" | E="Jack et al. (2023), p. 3163"
    B  entered values: B=0.02  fmt 0%
[154] A="Average take-up rate in treatment group" | D="This is the take-up rate for the 96% asset-collateralized loan, which is highest out of all groups. The treatment group from the study also includes loans with guarantors and partial deposits, which have lower take-up rates. We can therefore expect the effect of the loan to be even larger." | E="Jack et al. (2023), p. 3163"
    B  =B36   <- as written in B154  fmt 0.00%
        values: B=0.443
[155] A="Local Average Treatment Effect (LATE), assuming loan take-up was independent of income." | D="Note: the assumption likely doesn't hold, but since we expect poorer farmers to be more likely to take up asset-collateralized loans, this assumption is a conservative estimate."
    B  =B152/(B154-B153)   <- as written in B155  fmt 0.000
        values: B=0
[157] A="Costs/Disbenefits to beneficiaries"
[158] D="I assume that there are no health benefits or disbenefits to the intervention."
    A  ="Health disbenefits per "&$B$5&" per year"   <- as written in A158  (pattern 1 of 3 in this row)
        values: A=Health disbenefits per household per yea…
    B  entered values: B=0  fmt #,##0.00
    C  ="DALY/"&$B$5&"/year"""   <- as written in C158  (pattern 2 of 3 in this row)
        values: C=DALY/household/year"
    L  =(I158+J158)/2   <- as written in L158  (pattern 3 of 3 in this row)
        values: L=0
    E:K  EMPTY (no value, no formula)
[159] A="Cost per beneficiary per year [Optional, delete if a DALY/$ CEA]" [note] | D="Already included in income effect."
    B  entered values: B=0  fmt [$$]#,##0.00
    C  ="$/"&$B$5&"/year"   <- as written in C159  (pattern 1 of 2 in this row)
        values: C=$/household/year
    L  =(I159+J159)/2   <- as written in L159  (pattern 2 of 2 in this row)
        values: L=0
    E:K  EMPTY (no value, no formula)
[161] A="Total impact per person per year"
[162] A="Number of consumption doublings per loan" | C="consumption doublings"
    B  =B116+B155   <- as written in B162  fmt #,##0.00
        values: B=2.21449739
[165] A="Reach of intervention"
[167]
    A  ="Number of "&$B$5&"s can reach a year when at scale"   <- as written in A167
        values: A=Number of households can reach a year wh…
[168] A="Number of smallholder farmers that own 1 to 3 cows in Kenya" | C="farmers" | D="Target group" | E="JAGST Vol. 20(1) 2021 Smallholder dairy farming 1 SMALLHOLDER DAIRY FARMING CHARACTERISATION, TYPOLOGIES AND DETERMINANTS IN NAK"
    B  entered values: B=1800000  fmt #,##0
    J  =IF(I168="","", B168+(B168-I168))   <- as written in J168  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J168-$I168)=0,B168, NORMINV(rand(), AVERAGE($B168,(I168+J168)/2), (($J168-$I168)/(1.96*2))))   <- as written in K168  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=1800000
    L  =(I168+J168)/2   <- as written in L168  (pattern 3 of 3 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[169] A="Percentage that already has a water tank > 2,500 L" | C="% reduction" | D="Not everyone in this group needs a water tank" | E="Jack et al. (2023), Table 2"
    B  entered values: B=0.241  fmt 0.0%
    J  =IF(I169="","", B169+(B169-I169))   <- as written in J169  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J169-$I169)=0,B169, NORMINV(rand(), AVERAGE($B169,(I169+J169)/2), (($J169-$I169)/(1.96*2))))   <- as written in K169  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.241
    L  =(I169+J169)/2   <- as written in L169  (pattern 3 of 3 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[170] A="ACL take-up rate" | C="%" | D="Not everyone in this group wants a loan. Note: take-up rate depends on collateralization rate. Changing the collateralization rate should affect the take-up rate. See paper for take-up rates for different loan types." | E="Jack et al. (2023)"
    B  =B36   <- as written in B170  fmt 0.00%
        values: B=0.443
[171] A="Payback rate" | C="%" | D="Not everyone in this group pays back the loan" | E="Jack et al. (2023)"
    B  =B13   <- as written in B171  fmt 0.00%
        values: B=0.993
[172] A="Number of smallholder farmers that own 1 to 3 cows but do not own a water tank > 2,500 L and they want a loan and they can pay it back." | D="Calculation" | E="-"
    B  =B168*(1-B169)*B170*B171   <- as written in B172  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=600990.0138
    C  =$B$5&"s/year"""   <- as written in C172  (pattern 2 of 4 in this row)
        values: C=households/year"
    K  =K168*K169   <- as written in K172  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=433800
    L  =(I172+J172)/2   <- as written in L172  (pattern 4 of 4 in this row)
        values: L=0
    F:J  EMPTY (no value, no formula)
[173] A="What percentage of that group does the charity aim to reach?" | D="Conservative guess" | E="-"
    B  entered values: B=0.15  fmt 0%
[174] D="Best guess" | E="-"
    A  ="Number of years to reach "&B173*100&"% of these farmers."   <- as written in A174
        values: A=Number of years to reach 15% of these fa…
    B  entered values: B=6  fmt #,##0
[175] A="Number of farming households reached per year" | D="Calculation" | E="-"
    B  =(B172*B173)/B174   <- as written in B175  fmt #,##0
        values: B=15024.75035
[177]
    A  ="Total number of "&$B$5&"s can reach a year when at scale"   <- as written in A177
        values: A=Total number of households can reach a y…
[178]
    A  ="Number of "&$B$5&"s reached per year, at scale"   <- as written in A178  (pattern 1 of 5 in this row)
        values: A=Number of households reached per year, a…
    B  =B175   <- as written in B178  (pattern 2 of 5 in this row)  fmt #,##0
        values: B=15024.75035
    C  =$B$5&"s/year"   <- as written in C178  (pattern 3 of 5 in this row)
        values: C=households/year
    K  =K172   <- as written in K178  (pattern 4 of 5 in this row)  fmt #,##0
        values: K=433800
    L  =(I178+J178)/2   <- as written in L178  (pattern 5 of 5 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[180] A="Interim Result 1 – cost effectiveness, at scale, assume success, ignoring counterfactuals"
[181] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$61+B$62*B182   <- as written in B181  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=441120.7068, K=#REF!
    L  =(I181+J181)/2   <- as written in L181  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[182] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B,K  =B178   <- as written in B182  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=15024.75035, K=433800
    C  =$B$5&"s/year"""   <- as written in C182  (pattern 2 of 3 in this row)
        values: C=households/year"
    L  =(I182+J182)/2   <- as written in L182  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[183] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B  =B$162*B182   <- as written in B183  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=33272.27042
    C  =$B$6&"/year"   <- as written in C183  (pattern 2 of 4 in this row)
        values: C=Consumption doublings/year
    K  =#REF!*K182   <- as written in K183  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I183+J183)/2   <- as written in L183  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[184] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B183/(B181/1000)   <- as written in B184  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=75.42668005, K=#REF!
    C  =$B$6&"/$1000"   <- as written in C184  (pattern 2 of 3 in this row)
        values: C=Consumption doublings/$1000
    L  =(I184+J184)/2   <- as written in L184  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[185] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B181/B183   <- as written in B185  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=13.2579082
    C  ="$/"&$B$6   <- as written in C185  (pattern 2 of 2 in this row)
        values: C=$/Consumption doublings
[187] A="% of costs that are fixed"
    B  =B22/B181   <- as written in B187  fmt 0.0%
        values: B=0.6347468973
[189] A="Tractability & counterfactuals"
[190] A="Probability of success etc"
[191] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%"
    B  entered values: B=1  fmt 0%
[192] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=4
[193] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0.4  fmt 0%
[194] A="Counterfactuals due to change happening anyway"
[195] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="E.g. Precision Development is also working in Kenya"
    B  entered values: B=0.05  fmt 0%
[196] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B195)),"never")   <- as written in B196  fmt 0.0
        values: B=13.51340733
[197] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B192&"yrs"   <- as written in A197  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B195)^B192   <- as written in B197  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.18549375
[198] C="%"
    A  =" In case useful: Total prob. change happens within "&B192&"yrs"   <- as written in A198  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B191)*(1-B195)^B192   <- as written in B198  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=1
[199]
    A  ="Counterfactuals due to treated "&B5&"s who would get treatment anyway"   <- as written in A199
        values: A=Counterfactuals due to treated household…
[200] A="Percent reached who would receive treatment if no new charity"
[202] A="Interim Result 2 – cost effectiveness, at scale"
[203] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B204)   <- as written in B203  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=61.43550232
    C  =$B$6&"/$1000"   <- as written in C203  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/$1000
[204] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =(B$185*1/(B$191*(1-B$197)))/(1-B200)   <- as written in B204  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=16.27723323
    C  ="$/"&$B$6   <- as written in C204  (pattern 2 of 2 in this row)
        values: C=$/Consumption doublings
[208] A="Timing to scale and discounting"
[209] A="This section provides a check on the timeline, below. The timeline is easier to read and understand and should give the same result. As such keep some of the calcualtions here hidden."
[211] A="Timing for fixed costs"
[212] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
    B  entered values: B=0.04  fmt 0.0%
[213] A="Period [1] – scaling costs"
[214] A="Cost period begins in year __ [fixed]" | C="Year"
    B  entered values: B=1  fmt #,##0
[215] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
    B  entered values: B=3  fmt #,##0
[216] A="Costs at period start" | C="$" | E="-"
    B  =B$21   <- as written in B216  fmt [$$]#,##0
        values: B=130000
[217] A="Costs at period end" | C="$"
    B  =B$22   <- as written in B217  fmt [$$]#,##0
        values: B=280000
[218] A="Step1: Increase per year" | C="$"
    B  =(B217-B216)/(B215-B214)   <- as written in B218  fmt [$$]#,##0
        values: B=75000
[219] A="Step2: Total length of period" | C="years"
    B  =B215-B214+1   <- as written in B219  fmt #,##0.00
        values: B=3
[220] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$212)^B219   <- as written in B220  fmt 0.00%
        values: B=0.884736
[221] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B216*((1-B220)) + B218*((1-B220)/(B$212)-1-(B219-1)*B220)) /(B$212))   <- as written in B221  fmt [$$]#,##0
        values: B=584848
[222] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B221*(1-B$212)^(B214-1)   <- as written in B222  fmt [$$]#,##0
        values: B=584848
[223] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B216*((1-(1-B$212)^(B215-B214+1))) + ((B217-B216)/(B215-B214))*((1-(1-B$212)^(B215-B214+1))/(B$212)-1-((B215-B214+1)-1)*(1-B$212)^(B215-B214+1))) /(B$212)) *(1-B$212)^(B214-1)   <- as written in B223  fmt [$$]#,##0
        values: B=584848
[224] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$192<B214,0, IF(B$192>B215,B223, ((B216*((1-(1-B$212)^(B$192-B214+1))) + B218*((1-(1-B$212)^(B$192-B214+1))/(B$212)-1-((B$192-B214+1)-1)*(1-B$212)^(B$192-B214+1))) /(B$212)) *(1-B$212)^(B214-1) ))   <- as written in B224  fmt [$$]#,##0
        values: B=584848
[225] A="Period [2] – ongoing costs"
[226] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
    B  =B$215+1   <- as written in B226  fmt #,##0
        values: B=4
[227] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year"
    B  entered values: B=6
[228] A="Costs each year over period are" | C="$/year"
    B  =B$22   <- as written in B228  fmt [$$]#,##0
        values: B=280000
[229] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B227="ongoing", B228/B$212, B228*((1-(1-B$212)^B227))/(B$212)) - B228*((1-(1-B$212)^(B226-1)))/(B$212))   <- as written in B229  fmt [$$]#,##0
        values: B=713847.4721
[230] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$192<B226,0,IF(B$192>=B227,B229, ( B228*((1-(1-B$212)^B$192))/(B$212) - B228*((1-(1-B$212)^(B226-1)))/(B$212) )))   <- as written in B230  fmt [$$]#,##0
        values: B=247726.08
[232] A="Fixed costs: Other – one off costs"
    B  =IF(B$23=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B232  fmt #,##0
        values: B=← You have $0 one-off costs so can ignor…
[233] A="Costs are spread out starting in year __" | C="Year"
    B  entered values: B=2
[234] A="Costs are spread out ending in year __" | C="Year"
    B  entered values: B=2
[235] A="Costs each year over period are"
    B  =B$23/(B234-B233+1)   <- as written in B235  fmt [$$]#,##0
        values: B=0
[236] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B234="ongoing", B235/B$212, B235*((1-(1-B$212)^B234))/(B$212)) - B235*((1-(1-B$212)^(B233-1)))/(B$212))   <- as written in B236  fmt [$$]#,##0
        values: B=0
[237] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$192<B233,0,IF(B$192>=B234,B236, ( #REF!*((1-(1-B$212)^B$192))/(B$212) - #REF!*((1-(1-B$212)^(B233-1)))/(B$212) )))   <- as written in B237  fmt [$$]#,##0
        values: B=0
[239] A="Timing for impacts and variable costs"
[240] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%" | D="Population growth rate of Kenya" | E="https://www.macrotrends.net/global-metrics/countries/KEN/kenya/population-growth-rate"
    B  entered values: B=0.02  fmt 0%
[241] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%" | D="N/A"
    B  entered values: B=0  fmt 0%
[242] A="Effective discount rate, for reach of costs over time" [note]
    B  =B$212   <- as written in B242  fmt 0.0%
        values: B=0.04
[243] A="Effective discount rate, for reach of impacts over time"
    B  =B$68+B$195-(B240+B241)   <- as written in B243  fmt 0.0%
        values: B=0.07
[244] A="Period [1] – initial scaling [scale increases each year]"
[245] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
    B  entered values: B=0  fmt #,##0
[246] A="Number of people reached in first year of period 1 [suggest: 0]" [note] | C="People"
    B  entered values: B=0  fmt #,##0
[247] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
    B  entered values: B=5  fmt #,##0
[248] A="Cost in first year of period"
    B  =B246*$B$40   <- as written in B248  fmt [$$]#,##0
        values: B=0
[249] A="Impact in frist year of period"
    B  =B246*B$162   <- as written in B249  fmt #,##0
        values: B=0
[250]
    A  ="Additional "&$B$5&"s reached per year when at scale"   <- as written in A250  (pattern 1 of 3 in this row)
        values: A=Additional households reached per year w…
    B  =B$178   <- as written in B250  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=15024.75035
    C  =$B$5&"/year"   <- as written in C250  (pattern 3 of 3 in this row)
        values: C=household/year
[251]
    A  ="Additional "&$B$5&"s reached each year when scaling"   <- as written in A251  (pattern 1 of 3 in this row)
        values: A=Additional households reached each year …
    B  =(B250-B246)/(B247-B245)   <- as written in B251  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=3004.950069
    C  =$B$5&"/year"   <- as written in C251  (pattern 3 of 3 in this row)
        values: C=household/year
[252] A="Additional cost each year when scaling" | C="$/year"
    B  =B$62*B251   <- as written in B252  fmt [$$]#,##0
        values: B=32224.14137
[253] A="Additional impact each year when scaling"
    B  =B$162*B251   <- as written in B253  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6654.454084
    C  =$B$6&"/year"   <- as written in C253  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/year
[254] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B248*((1-(1-B$242)^(B247-B245+1))) + B252*((1-(1-B$242)^(B247-B245+1))/(B$242)-1-((B247-B245+1)-1)*(1-B$242)^(B247-B245+1))) /(B$242)) *(1-B$242)^(B245-1)   <- as written in B254  fmt [$$]#,##0
        values: B=434074.5487
[255] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B193* IF(B$192<B245,0, IF(B$192>B247,B254, ((B$62*B246*((1-(1-B$242)^(B$192-B245+1))) + B252*((1-(1-B$242)^(B$192-B245+1))/(B$242)-1-((B$192-B245+1)-1)*(1-B$242)^(B$192-B245+1))) /(B$242)) *(1-B$242)^(B245-1) ))   <- as written in B255  fmt [$$]#,##0
        values: B=118890.8922
[256] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B249*((1-(1-B$243)^(B247-B245+1))) + B253*((1-(1-B$243)^(B247-B245+1))/(B$243)-1-((B247-B245+1)-1)*(1-B$243)^(B247-B245+1))) /(B$243)) *(1-B$243)^(B245-1)   <- as written in B256  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=82597.66635
    C  =$B$6   <- as written in C256  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[257] A="Period [2] – running at scale [scale is now constant each year]"
[258] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
    B  =B$247+1   <- as written in B258  fmt #,##0
        values: B=6
[259] A="Impact period ends on year ___ OR "ongoing"" | B="ongoing" | C="Year"
[260] A="Annual number of people reached"
    B  =B$178   <- as written in B260  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=15024.75035
    C  =$B$5&"/year"   <- as written in C260  (pattern 2 of 2 in this row)
        values: C=household/year
[261] A="Annual cost" | C="$/year"
    B  =B$62*B260   <- as written in B261  fmt [$$]#,##0
        values: B=161120.7068
[262] A="Annual Impact"
    B  =B$162*B260   <- as written in B262  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=33272.27042
    C  =$B$6&"/year"   <- as written in C262  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/year
[263] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B259="ongoing", B261/B$242, B261*((1-(1-B$242)^B259))/(B$242)) - B261*((1-(1-B$242)^(B258-1)))/(B$242))   <- as written in B263  fmt [$$]#,##0
        values: B=3284335.634
[264] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$193* IF(B$192<B258,0,IF(B$192>=B259,B263, ( B261*((1-(1-B$242)^B$192))/(B$242) - B261*((1-(1-B$242)^(B258-1)))/(B$242) ) ))   <- as written in B264  fmt [$$]#,##0
        values: B=0
[265] A="NPV of impact over period [assumes steady]"
    B  =(IF(B259="ongoing", B262/B$243, B262*((1-(1-B$243)^B259))/(B$243)) - B262*((1-(1-B$243)^(B258-1)))/(B$243))   <- as written in B265  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=330673.3079
    C  =$B$6   <- as written in C265  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[266] A="Total vairable costs"
[267] A="Total NPV of variable costs over period"
    B  =B$254+B$263   <- as written in B267  fmt [$$]#,##0
        values: B=3718410.183
[270] A="Total discounted costs accounting for chance of success"
[271] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$223+B$236+B$229+B$254+B$263   <- as written in B271  fmt [$$]#,##0
        values: B=5017105.655
[272] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$224+B$237+B$230+B$255+B$264   <- as written in B272  fmt [$$]#,##0
        values: B=951464.9722
[273] A="Total expected cost per successful charity" | C="$"
    B  =B271+((1-B$191)/B$191)*B272   <- as written in B273  fmt [$$]#,##0
        values: B=5017105.655
[275] A="Total discounted costs and impact over time"
[276] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B273   <- as written in B276  fmt #,##0
        values: B=5017105.655
[277] A="Total impact, NPV"
    B  =B$256+B$265   <- as written in B277  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=413270.9742
    C  =$B$6   <- as written in C277  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[281] A="[OPTIONAL] Costs/savings to governments and other charities"
[282] A="↓ Hidden by default but reveal if you want to use ↓"
[283] A="1. KEY ASSUMPTIONS" [note]
[284] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[285] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[286] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[287] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[289] A="2. NON-CHARITY COSTS" [note]
[290] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[291] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[292] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$5&" per year"   <- as written in A292
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[294] A="3. NON-CHARITY COSTS TIMING"
[295] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[296] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B290*(1-B$212)^(B295-1)   <- as written in B296  fmt [$$]#,##0
        values: B=0
[297] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[298] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B259   <- as written in B298  fmt #,##0
        values: B=ongoing
[299] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B298="ongoing", B291/B$212, B291*((1-(1-B$212)^B298))/(B$212)) - B291*((1-(1-B$212)^(B297-1)))/(B$212))   <- as written in B299  fmt [$$]#,##0
        values: B=0
[300] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$5&" per year"   <- as written in A300
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[301] A="Total variable costs (discounted)" [note] | C="$"
    B  =B292/B$62*B$267*(1-B$242)^B300   <- as written in B301  fmt [$$]#,##0
        values: B=0
[302] A="Total non-charity costs"
    B  =B301+B299+B296   <- as written in B302  fmt [$$]#,##0
        values: B=0
[304] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[305] A="Would this money have been spent anyway?" | B="Yes/no"
[306]
    A:B  =A195   <- as written in A306  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0.05
[307]
    A:B  =A196   <- as written in A307
        values: A=In case useful: Number yrs until 50%+ ch…, B=13.51340733
[308] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[310] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B193/2   <- as written in B310  fmt 0%
        values: B=0.2
[311] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B310*B302   <- as written in B311  fmt [$$]#,##0
        values: B=0
[312] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B302+((1-B$191)/B$191)*B311   <- as written in B312  fmt [$$]#,##0
        values: B=0
[314] A="5. RESULTS"
[315] A="Average consumption in country/location" | C="$"
    B  =(B286*(10^9)*B287)/(B285*(10^6))   <- as written in B315  fmt [$$]#,##0
        values: B=#DIV/0!
[316] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B302*B284/(B285*(10^6))   <- as written in B316  fmt [$$]#,##0.00
        values: B=#DIV/0!
[317] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B316/B315))/ln(2)   <- as written in B317  fmt 0.00000
        values: B=#DIV/0!
[318] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B317*(B285*10^6)   <- as written in B318  fmt 0
        values: B=#DIV/0!
[319] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B318*B$67   <- as written in B319  fmt 0
        values: B=#DIV/0!
[320]
    A  =$B$6&" total cost/benefit"   <- as written in A320  (pattern 1 of 3 in this row)
        values: A=Consumption doublings total cost/benefit
    B  =IF(C320="[DALY]",B319,IF(C320="[Consumption doublings]",B318,"please fill"))   <- as written in B320  (pattern 2 of 3 in this row)  fmt 0
        values: B=please fill
    C  =$B$6   <- as written in C320  (pattern 3 of 3 in this row)
        values: C=Consumption doublings
[321] A="↑ Hidden by default but reveal if you want to use ↑"
[324] A="Results"
[327] A="Timeline check"
[328] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[330] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$328=$B$214,$B$216,IF(C$328>$B$214,IF($B$215>=C$328,B330+$B$218,0),0))   <- as written in C330  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=205000, E=280000, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$328=$B$214,$B$216,IF(M$328>$B$214,IF($B$215>=M$328,H330+$B$218,0),0))   <- as written in M330  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$328=$B$214,$B$216,IF(AK$328>$B$214,IF($B$215>=AK$328,AI330+$B$218,0),0))   <- as written in AK330  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[331] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$328>=$B$226,IF(C$328<=$B$227,$B$228,0),0)   <- as written in C331  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=280000, G=280000, H=280000, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[332] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$328>=$B$233,IF(C$328<=$B$234,$B$235,0),0)   <- as written in C332  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[333] A="Total fixed costs"
    B:H,M:AK  =SUM(B330:B332)   <- as written in B333  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=280000, F=280000, G=280000, H=280000, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[334] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$328=$B$245,$B$248,IF(C$328>$B$245,IF($B$247>=C$328,B334+$B$252,0),0))   <- as written in C334  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=32224.14137, D=64448.28273, E=96672.4241, F=128896.5655, G=161120.7068, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$328=$B$245,$B$248,IF(M$328>$B$245,IF($B$247>=M$328,H334+$B$252,0),0))   <- as written in M334  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$328=$B$245,$B$248,IF(AK$328>$B$245,IF($B$247>=AK$328,AI334+$B$252,0),0))   <- as written in AK334  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[335] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$328>=$B$258,IF(C$328<=$B$259,$B$261,0),0)   <- as written in C335  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=161120.7068, M=161120.7068, N=161120.7068, O=161120.7068, P=161120.7068, Q=161120.7068, R=161120.7068, S=161120.7068, T=161120.7068, U=161120.7068, V=161120.7068, W=161120.7068, X=161120.7068, Y=161120.7068, Z=161120.7068, AA=161120.7068, AB=161120.7068, AC=161120.7068, AD=161120.7068, AE=161120.7068, AF=161120.7068, AG=161120.7068, AH=161120.7068, AI=161120.7068, AJ=161120.7068, AK=161120.7068
    I:L  EMPTY (no value, no formula)
[336] A="Total Variable costs"
    B:H,M:AK  =SUM(B334:B335)   <- as written in B336  fmt [$$]#,##0
        values: B=0, C=32224.14137, D=64448.28273, E=96672.4241, F=128896.5655, G=161120.7068, H=161120.7068, M=161120.7068, N=161120.7068, O=161120.7068, P=161120.7068, Q=161120.7068, R=161120.7068, S=161120.7068, T=161120.7068, U=161120.7068, V=161120.7068, W=161120.7068, X=161120.7068, Y=161120.7068, Z=161120.7068, AA=161120.7068, AB=161120.7068, AC=161120.7068, AD=161120.7068, AE=161120.7068, AF=161120.7068, AG=161120.7068, AH=161120.7068, AI=161120.7068, AJ=161120.7068, AK=161120.7068
    I:L  EMPTY (no value, no formula)
[337] A="Total costs"
    B:H,M:AK  =B333+B336   <- as written in B337  fmt [$$]#,##0
        values: B=0, C=162224.1414, D=269448.2827, E=376672.4241, F=408896.5655, G=441120.7068, H=441120.7068, M=161120.7068, N=161120.7068, O=161120.7068, P=161120.7068, Q=161120.7068, R=161120.7068, S=161120.7068, T=161120.7068, U=161120.7068, V=161120.7068, W=161120.7068, X=161120.7068, Y=161120.7068, Z=161120.7068, AA=161120.7068, AB=161120.7068, AC=161120.7068, AD=161120.7068, AE=161120.7068, AF=161120.7068, AG=161120.7068, AH=161120.7068, AI=161120.7068, AJ=161120.7068, AK=161120.7068
    I:L  EMPTY (no value, no formula)
[338] A="Total costs (if successful) discounted"
    B  =B333 + B336   <- as written in B338  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C333*(1-$B$212)^(C$328-1) + C336*(1-$B$242)^(C$328-1)   <- as written in C338  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=162224.1414, D=258670.3514, E=347141.306, F=361765.5117, G=374664.3549, H=359677.7807, M=126118.4884, N=121073.7488, O=116230.7989, P=111581.5669, Q=107118.3042, R=102833.5721, S=98720.22918, T=94771.42001, U=90980.56321, V=87341.34068, W=83847.68706, X=80493.77957, Y=77274.02839, Z=74183.06726, AA=71215.74457, AB=68367.11478, AC=65632.43019, AD=63007.13298, AE=60486.84766, AF=58067.37376, AG=55744.67881, AH=53514.89166, AI=51374.29599, AJ=49319.32415
    AK  =AK333/$B$212*(1-$B$212)^(AK$328-1) + AK336/$B$212*(1-$B$242)^(AK$328-1)   <- as written in AK338  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=1183663.78
    I:L  EMPTY (no value, no formula)
[339] A="NPV total costs, if charity successful"
    B  =SUM(B338:AK338)   <- as written in B339  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=5017105.655
    C  =IF(ROUND(B339,0)=ROUND(B271,0),"$","ERROR please check formulas are corect")   <- as written in C339  (pattern 2 of 2 in this row)
        values: C=$
[341] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B328>$B$192,0,B333)   <- as written in B341  fmt [$$]#,##0
        values: B=0, C=130000, D=205000, E=280000, F=280000, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[342] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$328>$B$192,0,$B$193*B336)   <- as written in B342  fmt [$$]#,##0
        values: B=0, C=12889.65655, D=25779.31309, E=38668.96964, F=51558.62618, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[343] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B341:B342)   <- as written in B343  fmt [$$]#,##0
        values: B=0, C=142889.6565, D=230779.3131, E=318668.9696, F=331558.6262, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[344] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B341*(1-$B$212)^(B$328-1) + B342*(1-$B$242)^(B$328-1)   <- as written in B344  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=142889.6565, D=221548.1406, E=293685.3224, F=293341.8527, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK341/$B$212*(1-$B$212)^(AK$328-1) + AK342/$B$242*(1-$B$242)^(AK$328-1)   <- as written in AK344  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[345] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B344:AK344)   <- as written in B345  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=951464.9722
    C  =IF(ROUND(B345,0)=ROUND(B272,0),"$","ERROR please check formulas are corect")   <- as written in C345  (pattern 2 of 2 in this row)
        values: C=$
[347] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$328=$B$245,$B$249,IF(C$328>$B$245,IF($B$247>=C$328,B347+$B$253,0),0))   <- as written in C347  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=6654.454084, D=13308.90817, E=19963.36225, F=26617.81634, G=33272.27042, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$328=$B$245,$B$249,IF(M$328>$B$245,IF($B$247>=M$328,H347+$B$253,0),0))   <- as written in M347  (pattern 2 of 2 in this row)
        values: M=0
    I:L  EMPTY (no value, no formula)
[348] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$328>=$B$258,IF(C$328<=$B$259,$B$262,0),0)   <- as written in C348
        values: C=0, D=0, E=0, F=0, G=0, H=33272.27042, M=33272.27042, N=33272.27042, O=33272.27042, P=33272.27042, Q=33272.27042, R=33272.27042, S=33272.27042, T=33272.27042, U=33272.27042, V=33272.27042, W=33272.27042, X=33272.27042, Y=33272.27042, Z=33272.27042, AA=33272.27042, AB=33272.27042, AC=33272.27042, AD=33272.27042, AE=33272.27042, AF=33272.27042, AG=33272.27042, AH=33272.27042, AI=33272.27042, AJ=33272.27042, AK=33272.27042
    I:L  EMPTY (no value, no formula)
[349] A="Total impact"
    B:H,M:AK  =SUM(B347:B348)   <- as written in B349
        values: B=0, C=6654.454084, D=13308.90817, E=19963.36225, F=26617.81634, G=33272.27042, H=33272.27042, M=33272.27042, N=33272.27042, O=33272.27042, P=33272.27042, Q=33272.27042, R=33272.27042, S=33272.27042, T=33272.27042, U=33272.27042, V=33272.27042, W=33272.27042, X=33272.27042, Y=33272.27042, Z=33272.27042, AA=33272.27042, AB=33272.27042, AC=33272.27042, AD=33272.27042, AE=33272.27042, AF=33272.27042, AG=33272.27042, AH=33272.27042, AI=33272.27042, AJ=33272.27042, AK=33272.27042
    I:L  EMPTY (no value, no formula)
[350] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C349*(1-$B$243)^(C$328-1)   <- as written in C350  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=6654.454084, D=12377.2846, E=17266.31201, F=21410.22689, G=24889.38876, H=23147.13155, M=21526.83234, N=20019.95408, O=18618.55729, P=17315.25828, Q=16103.1902, R=14975.96689, S=13927.64921, T=12952.71376, U=12046.0238, V=11202.80213, W=10418.60598, X=9689.303564, Y=9011.052315, Z=8380.278653, AA=7793.659147, AB=7248.103007, AC=6740.735796, AD=6268.884291, AE=5830.06239, AF=5421.958023, AG=5042.420961, AH=4689.451494, AI=4361.189889, AJ=4055.906597
    AK  =AK349/$B$243*(1-$B$243)^(AK$328-1)   <- as written in AK350  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=53885.61622
    I:L  EMPTY (no value, no formula)
[351] A="Total impact, NPV"
    B  =SUM(B350:AK350)   <- as written in B351  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=413270.9742
    C  =IF(ROUND(B351,0)=ROUND(B277,0),$B$6,"ERROR please check formulas are corect")   <- as written in C351  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[354] A="Result 3 – cost effectiveness, assume sucess"
[355] A="R3: Total cost, assume success" | C="$"
    B  =B$339   <- as written in B355  fmt [$$]#,##0
        values: B=5017105.655
[356] A="R3: Total reach of charity, assume success (not discounted)"
    B  =SUM(B$336:AG$336)/B$62   <- as written in B356  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=375618.7586
    C  =$B$5&" reached"   <- as written in C356  (pattern 2 of 2 in this row)
        values: C=household reached
[357] A="R3: Total impact, assume success"
    B  =B$351   <- as written in B357  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=413270.9742
    C  =$B$6   <- as written in C357  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[358] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =B357/(B355/1000)   <- as written in B358  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=82.37238811
    C  =$B$6&"/$1000"   <- as written in C358  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/$1000
[359] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B355/B357   <- as written in B359  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=12.13999039
    C  ="$/"&$B$6   <- as written in C359  (pattern 2 of 2 in this row)
        values: C=$/Consumption doublings
[362] A="** Result 4 – cost effectiveness FINAL RESULT **"
[363] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$339+((1-B$191)/B$191)*B$345   <- as written in B363  fmt [$$]#,##0
        values: B=5017105.655
[364] A="R4: Total impact"
    B  =B$351   <- as written in B364  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=413270.9742
    C  =$B$6   <- as written in C364  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[365] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B364/(B363/1000)   <- as written in B365  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=82.37238811
    C  =$B$6&"/$1000"   <- as written in C365  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/$1000
[366] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B363/B364   <- as written in B366  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=12.13999039
    C  ="$/"&$B$6   <- as written in C366  (pattern 2 of 2 in this row)
        values: C=$/Consumption doublings
[367] A="R4: Cost-effectiveness in DALY units ($/DALY)" | C="$/DALY"
    B  =B366/B67   <- as written in B367  fmt [$$]#,##0
        values: B=30.34997597
[369] A="Result 5 – cost effectiveness, inc. costs to government and other actors"
[370] A="DISBENEFITS MODEL (Preferred)"
[371] A="R5: Total cost (per successful charity)" | C="$"
    B  =B363   <- as written in B371  fmt [$$]#,##0
        values: B=5017105.655
[372] A="R5: Total impact, inc benefits/disbenefits of gov costs etc"
    B  =B364+B$320   <- as written in B372  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#VALUE!
    C  =$B$6   <- as written in C372  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[373] A="R5: Cost effectiveness per year (Impact/$1000)"
    B  =B372/(B371/1000)   <- as written in B373  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#VALUE!
    C  =$B$6&"/$1000"   <- as written in C373  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/$1000
[374] A="R5: Cost effectiveness per year ($/Impact)"
    B  =B371/B372   <- as written in B374  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#VALUE!
    C  ="$/"&$B$6   <- as written in C374  (pattern 2 of 2 in this row)
        values: C=$/Consumption doublings
[376] A="NEGATIVE COSTS MODEL (Alternative)"
[377] A="R6: Total cost, inc gov costs (reduced)" | C="$"
    B  =B363+B284*B312   <- as written in B377  fmt [$$]#,##0
        values: B=5017105.655
[378] A="R6: Total impact"
    B  =B364   <- as written in B378  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=413270.9742
    C  =$B$6   <- as written in C378  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[379] A="R6: Cost effectiveness per year (Impact/$1000)"
    B  =B378/(B377/1000)   <- as written in B379  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=82.37238811
    C  =$B$6&"/$1000"   <- as written in C379  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/$1000
[380] A="R6: Cost effectiveness per year ($/Impact)"
    B  =B377/B378   <- as written in B380  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=12.13999039
    C  ="$/"&$B$6   <- as written in C380  (pattern 2 of 2 in this row)
        values: C=$/Consumption doublings
```
