# 1.a MAIN Indonesia CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Expected" | C="UseCarlo" | D="p05" | E="p95" | F="Param1" | G="Param2" | H="Param3" | I="NO EDIT" | J="Units" | K="Distr. mean" | L="Distr. median" | N="Description" | O="Source" | P="Comments" | Q="Replies"
[2] A="Description of intervention" | I="DO NOT EDIT COLUMN" | K="FORMULA DO NOT EDIT THIS COLUMN"
[3] A="• We model an advocacy charity with the main objective of achieving the reformulation of sodium high foods to a level according to WHO recommended benchmarks. • We model the introduction of food reformulation. See rationale in tab 4. Benefits • The charity conducts formative research and advocacy, with some additional capacity for firm support. • Benefits, and economic costs of reformulation (whic…"
[4] A="Modelled for Indonesia"
    K  =SWITCH(C4:C212, "Normal", (D4:D212+E4:E212)/2, "Lognormal", EXP((LN(D4:D212)+LN(E4:E212))/2 + ((LN(E4:E212)-(LN(D4:D212)+LN(E4:E212))/2)/1.645)^2/2),,"")   <- as written in K4  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: K=
    L  =SWITCH(C4:C212, "Normal", (D4:D212+E4:E212)/2, "Lognormal", EXP((LN(D4:D212)+LN(E4:E212))/2),,"")   <- as written in L4  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=
[7] A="Tractability & counterfactuals"
[8] A="Probability of success etc"
[9] A="Probability per year that change would happen anyway" [note] | C="Beta" | J="%" | N="We were uncertain on how to model this. A very rough approach is as follows: Santos identifies that while ~17 upper middle income countries had reformulation policies in 2019, vs ~15 in 2014, a growth of 0.4 countries per year. Taking the odds from 2019, that would mean that for 54 UMCs, the odds of being an UMC that implements reformulation in 2020 are ~ 0.5 in 17. Maybe between 1 and 3%" | O="Santos et al. (2021)"
    B,D:E  entered values: B=0.02, D=0.01, E=0.03  fmt 0%
    K:L  entered values: K=#N/A, L=#N/A  fmt #,##0.00
[10] A="In case useful: Number yrs until 50%+ change happens anyway"
    B  =IFERROR(LOG(0.5,(1-B9)),"never")   <- as written in B10  fmt 0.0
        values: B=34.30961849
[11] A="Probability of success caused by the work of the charity" | C="Normal" | J="%" | N="For more on this input, see Section 4.1 of report"
    B,D:E  entered values: B=0.1, D=0.05, E=0.15  fmt 0%
    K:L  entered values: K=0.1, L=0.1  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[12] A="Last year charity runs if unsuccessful" | C="LogNormal" | J="Year" | N="We account for failure in introduction of policy alone, not of implementation. We expect charities to pivot to other countries quite early if no traction is gained."
    B,D:E  entered values: B=3, D=2, E=4
    K:L  entered values: K=2.891902069, L=2.828427125  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[13]
    A  =" In case useful: Total prob. change happens in timeframe ("&B12&"yrs)"   <- as written in A13  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B11)*(1-B9)^B12   <- as written in B13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.1529272
[15] A="Costs"
[16] A="Key assumptions"
[17] A="Discount rate, for costs" | J="%" | N="Standard input in CE."
    B  entered values: B=0.04  fmt 0.0%
[19] A="1. FIXED CHARITY COSTS"
[20] A="Period 1 – initial scaling" | N="This section assumes a linear increase in fixed costs during the scaling period"
[21] A="Cost period 1 begins in year" | J="Year" | N="See rationale here."
    B  entered values: B=1  fmt #,##0
[22] A="Cost period 1 ends in year" | C="LogNormal" | J="Year" | N="See rationale here."
    B,D:E  entered values: B=3, D=2, E=4  fmt #,##0
    K:L  entered values: K=2.891902069, L=2.828427125  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[23] A="Annual Costs at period 1 start" | C="LogNormal" | J="$" | N="Accounts for Seed Grant. Seed grant estimate for 90% confidence interval for CE seed grant is $100k to $190k."
    B,D:E  entered values: B=130000, D=100000, E=170000  fmt [$$]#,##0
    K:L  entered values: K=132090.9587, L=130384.0481  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[24] A="Annual Costs at period 1 end (growth in operational costs)" | C="LogNormal" | J="$" | N="Accounts for expected growth from seed to start-up stage. We often keep this stable across all investigations in the research round."
    B,D:E  entered values: B=250000, D=150000, E=400000  fmt [$$]#,##0
    K:L  entered values: K=256079.77, L=244948.9743  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[25] A="Additional initial research budget" | C="LogNormal" | J="$" | N="Initial Upfront costs of a research study. Initial upfront research costs, see rationale here. Note we did this for a 24hr urinary sodium test but it seems likely that a spot test works just as well by running models to adjust it to 24hr parameters. This may mean this is an overestimate but we don't think its a large driver of cost-effectiveness so keep the conservative estimate."
    B,D:E  entered values: B=25000, D=12000, E=45000  fmt [$$]#,##0
    K:L  entered values: K=25190.97759, L=23237.90008  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[26] A="Annual Costs at period 1 end [default: $250,000]" | J="$"
    B  =B24+B25   <- as written in B26  fmt [$$]#,##0
        values: B=275000
[27] A="Total fixed costs over period 1, NPV" | J="$"
    B  =B31*(1-B$17)^(B21-1)   <- as written in B27  fmt [$$]#,##0
        values: B=577840
[28] A="Increase per year" | J="$"
    B  =(B26-B23)/(B22-B21)   <- as written in B28  fmt [$$]#,##0
        values: B=72500
[29] A="Total length of period" | J="years"
    B  =B22-B21+1   <- as written in B29  fmt #,##0.00
        values: B=3
[30] A="Cumulative discount multiplier over period" | J="%"
    B  =(1-B$17)^B29   <- as written in B30  fmt 0.00%
        values: B=0.884736
[31] A="Total fixed costs of period at starting year of period" | J="$" | N="Formula based on SUM (a+kb)r^k, where k is variable 0→year (C10) and a is base cost (C19) and b is annual addition (C14) and r is the discount rate (C5)"
    B  =((B23*((1-B30)) + B28*((1-B30)/(B$17)-1-(B29-1)*B30)) /(B$17))   <- as written in B31  fmt [$$]#,##0
        values: B=577840
[32] A="Total fixed costs over period, NPV (single line formula version)" | J="$"
    B  =((B23*((1-(1-B$17)^(B22-B21+1))) + ((B26-B23)/(B22-B21))*((1-(1-B$17)^(B22-B21+1))/(B$17)-1-((B22-B21+1)-1)*(1-B$17)^(B22-B21+1))) /(B$17)) *(1-B$59)^(B21-1)   <- as written in B32  fmt [$$]#,##0
        values: B=577840
[33] A="Total fixed costs over period 1, NPV, if not successful" | J="$"
    B  =IF(B$12<B21,0, IF(B$12>B22,B27, ((B23*((1-(1-B$17)^(B$12-B21+1))) + B28*((1-(1-B$17)^(B$12-B21+1))/(B$17)-1-((B$12-B21+1)-1)*(1-B$17)^(B$12-B21+1))) /(B$17)) *(1-B$17)^(B21-1) ))   <- as written in B33  fmt [$$]#,##0
        values: B=577840
[34] A="Period 2 – implementation costs"
[35] A="Cost period 2 begins in year" | J="Year"
    B  =B22+1   <- as written in B35  fmt #,##0
        values: B=4
[36] A="Cost period 2 ends on year" | C="LogNormal" | J="Year" | N="We expect the charity to support with implementation for some time post- policy introduction. Three years post-introduction is our best guess for this."
    B,D:E  entered values: B=7, D=5, E=8
    K:L  entered values: K=6.389422996, L=6.32455532  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[37] A="Annual fixed costs in this period" | J="$" | N="Charity running costs, as per here." | O="-"
    B  =B24   <- as written in B37  fmt [$$]#,##0
        values: B=250000
[38] A="Total fixed costs over period 2, NPV" | J="$"
    B  =(IF(B36="ongoing", B37/B$17, B37*((1-(1-B$17)^B36))/(B$17)) - B37*((1-(1-B$17)^(B35-1)))/(B$17)) *(1-B$17)^(B35-1)   <- as written in B38  fmt [$$]#,##0
        values: B=737032.2107
[39] A="Total fixed costs over period 2, NPV, if not successful" | J="$"
    B  =IF(B$12<B35,0,IF(B$12>B36,B38, B37*((1-(1-B$17)^B$12))/(B$17) - B37*((1-(1-B$17)^(B35-1)))/(B$17) )) *(1-B$17)^(B35-1)   <- as written in B39  fmt [$$]#,##0
        values: B=0
[42] A="2. VARIABLE CHARITY COSTS"
[43] A="Technical Assistance of some form"
[44] A="Cost of technical assistance (Labor)" | C="LogNormal" | J="$/year" | N="We figure we will need highly qualified staff. Estimate is ancored around the median average salary for someone with a bachelors" | O="https://www.ceicdata.com/en/indonesia/monthly-average-wage-by-education-level"
    B  =288.85*12   <- as written in B44  fmt [$$]#,##0.00
        values: B=3466.2
    D:E  entered values: D=1000, E=8000  fmt [$$]#,##0.00
    K:L  entered values: K=3453.761074, L=2828.427125  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[45] A="Ratio technician to industry player" | C="LogNormal" | J="Ratio" | N="We figure an appropriate ratio will be 2 to 1 with a large manufacturer, assuming also that in a country as large as Indonesia there will be medium and small firms also requesting support."
    B  entered values: B=1.5  fmt #,##0
    D:E  entered values: D=0.5, E=3
    K:L  entered values: K=1.420531859, L=1.224744871  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[46] A="Number of industry players reached" | C="Normal" | J="Firms" | N="We figure we will help large industry players. The number is a guess"
    B  entered values: B=255  fmt #,##0
    D:E  entered values: D=10, E=500
    K:L  entered values: K=255, L=255  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[47] A="Years support is given" | C="LogNormal" | J="Years" | N="This is a subjective guess. We are unsure about the actual need for support, and account for that uncertainty in our parameters."
    B  entered values: B=2  fmt #,##0
    D:E  entered values: D=0.1, E=7
    K:L  entered values: K=1.92598357, L=0.8366600265  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[48] A="Total variable costs, NPV" | J="$"
    B  =B44*(B45*B46)*B47   <- as written in B48  fmt [$$]#,##0
        values: B=2651643
[49] A="Total variable costs, NPV, if not successful [Suggest: $0]" | J="$"
    B  entered values: B=0  fmt [$$]#,##0
[51] A="2. TOTAL CHARITY COSTS"
[52] A="Total costs if successful" | J="$"
    B  =B48+B38+B27   <- as written in B52  fmt [$$]#,##0
        values: B=3966515.211
[53] A="Total costs if not successful" | J="$"
    B  =B49+B39+B33   <- as written in B53  fmt [$$]#,##0
        values: B=577840
[54] A="Total expected cost per successful charity" | J="$"
    B  =B52+((1-B11)/B11)*B53   <- as written in B54  fmt [$$]#,##0
        values: B=9167075.211
[56] A="Effects per [person]"
[57] A="Key assumptions / data"
[58] A="One year of doubled consumption to DALYs [fixed]" | J="ratio"
    B  =1/2.3   <- as written in B58  fmt #,##0.000
        values: B=0.4347826087
[59] A="Discount rate, for impacts per person [fixed]" | J="%"
    B  entered values: B=0.014  fmt 0.0%
[61] A="Popoulation wide health improvements"
[62] A="Reformulation -> sodium reduction"
[63] A="Expected reduction in sodium consumption, per person" | C="Normal" | J="g/day/person" | N="See here for rationale"
    B  entered values: B=0.7796666667  fmt 0.000
    D:E  entered values: D=0.1545, E=1.42
    K:L  entered values: K=0.78725, L=0.78725  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[64] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | J="% change" | N="Some considerations are written in this cell, and I loosely followed guidance from FP, here. I apply a 50% reduction because I believe most of the evidence comes from very poor quality studies likely to overestimate the effect. Note the wide confidence interval in our estimate is already showing the degree of uncertainty in this model."
    B  entered values: B=-0.5  fmt 0%
[65] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | J="% change" | N="Some considerations are written in this cell, and I loosely followed guidance from FP, here. I apply a relatively small 20% reduction for external validity, agains noting that the confidence intervals for this estimate are wide. Most evidence comes from HICs which often have high baselines for sodium consumption, however given that Indonesia seems to have a higher sodium consumption than most HICs…"
    B  entered values: B=-0.2  fmt 0%
[66] A="Discounted reduction in sodium consumption, per person" | J="g/day/person"
    B  =B63*(1+B64)*(1+B65)   <- as written in B66  fmt #,##0.00
        values: B=0.3118666667
[67] A="Sodium reduction -> CVD risk"
[68] A="DALYs lost per 100,000 people" | C="Normal" | J="DALY/100,000" | N="DALYS lost per 100,000 people,hypertensive heart disease, stroke, and ischemic heart disease. Data from 2019" | O="https://vizhub.healthdata.org/gbd-results/?params=gbd-api-2019-permalink/56f6bf16fb75b45035fce37303bb67d0"
    B  =2366.47+3240.21+448.18   <- as written in B68  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6054.86
    D  =1976.88+2756.46+250.31   <- as written in D68  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=4983.65
    E  =2735.58+3642.45+550.68   <- as written in E68  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=6928.71
    K:L  entered values: K=5956.18, L=5956.18  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[69] A="DALYs lost per 1 person" | J="DALY" | O="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/7996d07e0874de01b6aaad9a593d4b4c"
    B  =B68/100000   <- as written in B69  fmt #,##0.00000
        values: B=0.0605486
[70] A="Expected reduction in risk of CVD event, per 2.15 gram sodium reduction" | C="Beta" | J="%" | N="See here for rationale"
    B,D:E  entered values: B=0.2, D=0.01, E=0.36  fmt 0%
    K:L  entered values: K=#N/A, L=#N/A  fmt #,##0.00
[71] A="Expected reduction in risk of CVD event, per sodium reduction in intervention" | N="We assume a linear relationship between sodium reductions and the risk reduction"
    B  =(B66*B70)/2.15   <- as written in B71  fmt 0%
        values: B=0.02901085271
[72] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | N="A standard reduction, given quality of studies and the fact that the estimates comes from a three or four studies."
    B  =-40%   <- as written in B72  fmt 0%
        values: B=-0.4
[73] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | N="We don't have a strong sense of how the relationship between sodium reduction and health would vary across countries or contexts, and think it likelier to stay the same than change. However we conservatively apply a discount as factors such as smoking, age population and other factors should have an effect."
    B  entered values: B=-0.2  fmt 0%
[74] A="Expected reduction in risk of CVD event, per sodium reduction in intervention"
    B  =B71*(1+B72)*(1+B73)   <- as written in B74  fmt 0%
        values: B=0.0139252093
[75] A="DALYs gained per person"
    B  =B69*B74   <- as written in B75  fmt #,##0.000000
        values: B=0.000843151928
[76] A="Timing of effect"
[77] A="Impact per person per year"
    B  =B75   <- as written in B77  fmt #,##0.000000
        values: B=0.000843151928
[78] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note]
    B  entered values: B=1
[79] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  entered values: B=1
[80] A="Value of impact in year of intervention (discounted), per person"
    B  =IF(B78="ongoing", B77/B$59, B77*((1-(1-B$59)^B78))/(B$59)) *(1-B$59)^(B79)   <- as written in B80  fmt #,##0.000000
        values: B=0.000831347801
[83] A="Costs/Disbenefits to beneficiaries"
[84] A="Economic costs of implementing reformulation, per person" | C="Normal" | J="$" | N="We model the economic costs of reformulation as a disbenefit for all individuals. This is because we interpret the WHO-CHOICE model as taking a societal perspective in its costing excercise. See here for more on that."
    B,D:E  entered values: B=0.06, D=0.04, E=0.08  fmt [$$]#,##0.00
    K:L  entered values: K=0.06, L=0.06  fmt #,##0.00
    F:I  EMPTY (no value, no formula)
[85] A="GDP Per Capita" | J="$" | O="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=ID"
    B  entered values: B=4788  fmt [$$]#,##0
[86] A="Households and NPISHs final consumption expenditure (% of GDP)" | J="%" | O="https://data.worldbank.org/indicator/NE.CON.PRVT.ZS?locations=ID"
    B  entered values: B=0.53  fmt 0%
[87] A="Consumption per capita" | J="$"
    B  =B85*B86   <- as written in B87  fmt [$$]#,##0
        values: B=2537.64
[88] A="Decrease in income" | J="%"
    B  =B84/B87   <- as written in B88  fmt 0.000000%
        values: B=2.36440157e-05
[89] A="Decrease in income converted to DALYs"
    B  =B58*(ln(1-B88)/ln(2))   <- as written in B89  fmt #,##0.0000000
        values: B=-1.48310902e-05
[90] A="Health disbenefits per beneficiary per year" | J="[DALY]/person/year"
    B  =B89   <- as written in B90  fmt #,##0.0000000
        values: B=-1.48310902e-05
[92] A="Total impact per person per year, in year of intervention (discounted)"
[93] A="Total net [health/consumption] impact per person per year" | J="[DALY]/person/year"
    B  =B90+B80   <- as written in B93  fmt #,##0.000000
        values: B=0.0008165167108
[96] A="Effects, reach of intervention"
[97] A="Key assumptions / data"
[98] A="Population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | J="%" | N="See here. We take UN Population Prospect estimates 2023 to 2100 for the population growth annualised rate of change."
    B  entered values: B=0.0008642652385  fmt 0.0000%
[99] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | J="%" | N="See here. We essentially assume that the problem is going to continue growing as it has been between 1990-2019. We expect that the discount rate applied, and timeline for benefits chosen, takes care of any potential flattening out of the issue."
    B  entered values: B=0.0053  fmt 0.00%
[100] A="Effective discount rate, for reach of costs over time"
    B  =B17-(B98+B99)   <- as written in B100  fmt 0.0%
        values: B=0.03383573476
[101] A="Effective discount rate, for reach of impacts over time"
    B  =B59+B9-(B98+B99)   <- as written in B101  fmt 0.0%
        values: B=0.02783573476
[104] A="Impact timing and calculations"
[105] A="Period 1 – running at scale"
[106] A="Impact period 1 begins on year ___ [previous period end +1]" | J="Year"
    B  entered values: B=3  fmt #,##0
[107] A="Impact period 1 ends on year ___ OR "ongoing" [suggest: 15]" | J="Year"
    B  entered values: B=100000  fmt #,##0
[108] A="Annual number of people reached in period 2" | J="People"
    B  entered values: B=277534123  fmt #,##0
[109] A="Total people reached over period 2, NPV, for costs" [note] | J="People"
    B  =IF(B107="ongoing", B108/B$100, B108*((1-(1-B$100)^B107))/(B$100)) - B108*((1-(1-B$100)^(B106-1)))/(B$100)   <- as written in B109  fmt #,##0
        values: B=7656719139
[110] A="Total people reached over period 2, NPV, for impacts" [note] | J="People"
    B  =IF(B107="ongoing", B108/B$101, B108*((1-(1-B$101)^B107))/(B$101)) - B108*((1-(1-B$101)^(B106-1)))/(B$101)   <- as written in B110  fmt #,##0
        values: B=9423082740
[112] A="Total reach"
[113] A="Total people reached, NPV, for costs" [note] | J="People"
    B  =B109   <- as written in B113  fmt #,##0
        values: B=7656719139
[114] A="Total people reached, NPV, for impacts" [note] | J="People"
    B  =B110   <- as written in B114  fmt #,##0
        values: B=9423082740
[117] A="Results"
[119] A="[DALY/$/impact] per person reached per year" | J="[DALY]/person/year"
    B  =B93   <- as written in B119  fmt #,##0.0000000
        values: B=0.0008165167108
[121] A="Number of people reached per year when at scale" | J="People/year"
    B  =B108   <- as written in B121  fmt #,##0
        values: B=277534123
[122] A="[DALY,$,impact] per year when at scale" | J="[DALY]/year"
    B  =B121*B119   <- as written in B122  fmt #,##0
        values: B=226611.2492
[123] A="Cost per year when at scale (charity costs only)" | J="$/year"
    B  =B48+B37   <- as written in B123  fmt [$$]#,##0
        values: B=2901643
[124] A="Cost effectiveness per year when at scale and giving TA ($/DALY)" | J="$/[DALY]"
    B  =B123/B122   <- as written in B124  fmt [$$]#,##0
        values: B=12.80449673
[125] A="Cost effectiveness per year when at scale (DALY/$1000)" | J="[DALY]/$1000"
    B  =1000*(1/B124)   <- as written in B125  fmt #,##0.00
        values: B=78.09756377
[127] A="Charity costs only"
[128] A="Number of people reached total, NPV" | J="People"
    B  =B114   <- as written in B128  fmt #,##0
        values: B=9423082740
[129] A="[DALY/$/impact] total, NPV" | J="[DALY]"
    B  =B119*B128   <- as written in B129  fmt #,##0
        values: B=7694104.524
[130] A="Cost total, NPV" | J="$"
    B  =B54   <- as written in B130  fmt [$$]#,##0
        values: B=9167075.211
[131] A="Cost effectiveness ($/DALY)" | J="$/[DALY]"
    B  =B130/B129   <- as written in B131  fmt [$$]#,##0.0
        values: B=1.191441471
[132] A="Cost effectiveness (DALY/$1000)" | C="output" | J="[DALY]/$1000"
    B  =1000*(1/B131)   <- as written in B132  fmt #,##0
        values: B=839.31945
    K:L  entered values: K=#N/A, L=#N/A  fmt #,##0.00
[133]
    B  ="Use this box ''B"&CELL("row",B132)&"'' ↑ for Dagger"   <- as written in B133
        values: B=Use this box ''B132'' ↑ for Dagger
[135] A="Charity costs and government costs"
[136] A="Cost-effectiveness, total costs (DALYs/$1000)"
    B  =1/B135*1000   <- as written in B136  fmt #,##0.00
        values: B=#DIV/0!
[139] A="Charity costs only (assume sucess)"
[140] A="Number of people reached total, NPV"
    B  =B114   <- as written in B140  fmt #,##0
        values: B=9423082740
[141] A="[DALY/$/impact] total, NPV"
    B  =B119*B128   <- as written in B141  fmt #,##0
        values: B=7694104.524
[142] A="Cost total, NPV"
    B  =B52   <- as written in B142  fmt [$$]#,##0
        values: B=3966515.211
[143] A="Cost effectiveness ($/DALY)"
    B  =B142/B141   <- as written in B143  fmt [$$]#,##0
        values: B=0.5155265565
[144] A="Cost effectiveness (DALY/$1000)"
    B  =1000*(1/B143)   <- as written in B144  fmt #,##0
        values: B=1939.764281
```
