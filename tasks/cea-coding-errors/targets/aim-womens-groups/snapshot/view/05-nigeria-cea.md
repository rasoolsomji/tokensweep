# Nigeria CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Expected" | C="UseCarlo" | D="p05" | E="p95" | F="Param1" | G="Param2" | H="Param3" | I="NO EDIT" | J="Units" | K="Distr. mean" | L="Distr. median" | N="Description" | O="Source"
    A  =IFERROR(IF(K4*L4*SUM(I3:I)+COUNTA(I3:I)=0,"Inputs",1/0),"YOU HAVE EDITED ROWS J K or L – PLEASE DO NOT DO THIS")   <- as written in A1
        values: A=Inputs
[2] A="Description of intervention" | I="DO NOT EDIT COLUMN" | K="FORMULA DO NOT EDIT THIS COLUMN"
[3] A="We are modelling training community health workers on how to facilitate 'participatory learning groups' on maternal and neonatal health. The facilitators will travel from area to area running groups with local women. The advantage of having them travel around is that it can be a full time job (e.g. 20 sessions in different areas per months rather than 1 session in their local area per month), whic…"
[4]
    K  =SWITCH(C4:C343, "Normal", (D4:D343+E4:E343)/2, "Lognormal", EXP((LN(D4:D343)+LN(E4:E343))/2 + ((LN(E4:E343)-(LN(D4:D343)+LN(E4:E343))/2)/1.645)^2/2), "Beta", F4:F343/(F4:F343+G4:G343), "", "", "output", "")   <- as written in K4  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=
    L  =SWITCH(C4:C343, "Normal", (D4:D343+E4:E343)/2, "Lognormal", EXP((LN(D4:D343)+LN(E4:E343))/2), "Beta", "Not Implemented", "", "", "output", "")   <- as written in L4  (pattern 2 of 2 in this row)  fmt 0.00
        values: L=
[6] A="Tractability & counterfactuals"
[7] A="Probability of success etc"
[8] A="Probability per year that change would happen anyway (even if no charity)" [note] | J="%"
    B  entered values: B=0  fmt 0%
[9] A="In case useful: Number yrs until 50%+ change happens anyway"
    B  =IFERROR(LOG(0.5,(1-B8)),"never")   <- as written in B9  fmt 0.0
        values: B=never
[10] A="Probability of success (that the expected impact happens) [suggest: 90% for direct, 30% for policy]" | C="Normal" | J="%"
    B,D:E  entered values: B=0.9, D=0.85, E=0.95  fmt 0%
    K:L  entered values: K=0.9, L=0.9  fmt 0.00
    F:I  EMPTY (no value, no formula)
[11] A="Last year charity runs if unsuccessful [suggest: 4]" | C="LogNormal" | J="years"
    B,D:E  entered values: B=2, D=1, E=4
    K:L  entered values: K=2.185668785, L=2  fmt 0.00
    F:I  EMPTY (no value, no formula)
[12]
    A  =" In case useful: Total prob. change happens in timeframe ("&B11&"yrs)"   <- as written in A12  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B10)*(1-B8)^B11   <- as written in B12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.9
[14] A="Reach of intervention"
[15] A="Key assumptions / data"
[16] A="Population" | O="Our World In Data"
    B  entered values: B=213401328  fmt #,##0
    N  entered values: N=2021
[17] A="Population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="Normal" | J="%" | N="Used average growth rate over next 30 years" | O="https://ourworldindata.org/grapher/population-growth-rates?tab=table"
    B  =average(filter('Other data tables'!O:O,'Other data tables'!K:K="Nigeria",'Other data tables'!M:M<2053))/100   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.01914193548
    D  =B17-0.011   <- as written in D17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.008141935484
    E  =B17+0.011   <- as written in E17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.03014193548
    K:L  entered values: K=0.01914193548, L=0.01914193548  fmt 0.00
    F:I  EMPTY (no value, no formula)
[18] A="Rural % of population" | C="Normal" | J="%" | N="2022. Unclear what the definition of "rural" is and how appropriate a match that is for the population who needs this intervention" | O="https://data.worldbank.org/indicator/SP.RUR.TOTL.ZS?locations=SL"
    B  entered values: B=0.46  fmt 0%
    D  =B18-0.1   <- as written in D18  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.36
    E  =B18+0.1   <- as written in E18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.56
    K:L  entered values: K=0.46, L=0.46  fmt 0.00
    F:I  EMPTY (no value, no formula)
[19] A="Change in rural % of population" | C="Normal" | J="%" | N="2012-2022 CAGR"
    B  =(B18-0.56)/10   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=-0.01
    D  =B19*2   <- as written in D19  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=-0.02
    E  entered values: E=0  fmt 0.00%
    K:L  entered values: K=-0.01, L=-0.01  fmt 0.00
    F:I  EMPTY (no value, no formula)
[20] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="Normal" | J="%" | N="Placeholder for now. This is a catch all for maternal, neonatal, child, and stillbirth"
    B,D:E  entered values: B=-0.02, D=-0.04, E=0  fmt 0.0%
    K:L  entered values: K=-0.02, L=-0.02  fmt 0.00
    F:I  EMPTY (no value, no formula)
[21] A="Effective discount rate, for reach of costs over time"
    B  =B47-(B17+B19)   <- as written in B21  fmt 0.0%
        values: B=0.03085806452
[22] A="Effective discount rate, for reach of impacts over time"
    B  =B171+B8-(B17+B20+B19)   <- as written in B22  fmt 0.0%
        values: B=0.02485806452
[24] A="Number of people you can reach over time"
[25] A="Period 1 – scaling"
[26] A="Impact period 1 begins in year __ [suggest: 0, suggest range 0-2]" | C="LogNormal" | J="Year"
    B,E  entered values: B=0, E=2  fmt #,##0
    D  entered values: D=0.5  fmt #,##0.0
    K:L  entered values: K=1.092834393, L=1  fmt 0.00
    F:I  EMPTY (no value, no formula)
[27] A="Impact period 1 ends (reaches end costs) in year __" | C="LogNormal" | J="Year"
    B,E  entered values: B=10, E=20  fmt #,##0
    D  entered values: D=4  fmt #,##0.0
    K:L  entered values: K=10.08114819, L=8.94427191  fmt 0.00
    F:I  EMPTY (no value, no formula)
[28] A="Number of people reached in first year of period 1 [suggest: 0]"
    B  entered values: B=0  fmt #,##0
[29] A="% of rural population covered at scale" | C="LogNormal" | J="People"
    B,D:E  entered values: B=0.02, D=0.01, E=0.04  fmt 0%
    K:L  entered values: K=0.02185668785, L=0.02  fmt 0.00
    F:I  EMPTY (no value, no formula)
[30] A="Number of people reached per year when at scale" | N="the number of people for whom PLA is available, but not the number attending PLA groups which is 10% of this number..."
    B  =B16*B18*B29   <- as written in B30  fmt #,##0
        values: B=1963292.218
[31] A="Increase per year"
    B  =(B30-B28)/(B27-B26)   <- as written in B31  fmt #,##0
        values: B=196329.2218
[32] A="Total people reached for a year over period 1, NPV, for costs" [note]
    B  =((B28*((1-(1-B$21)^(B27-B26+1))) + B31*((1-(1-B$21)^(B27-B26+1))/(B$21)-1-((B27-B26+1)-1)*(1-B$21)^(B27-B26+1))) /(B$21)) *(1-B$21)^(B26-1)   <- as written in B32  fmt #,##0
        values: B=8973673.876
[33] A="Total people reached for a year over period 1, NPV, for impacts" [note]
    B  =((B28*((1-(1-B$22)^(B27-B26+1))) + B31*((1-(1-B$22)^(B27-B26+1))/(B$22)-1-((B27-B26+1)-1)*(1-B$22)^(B27-B26+1))) /(B$22)) *(1-B$22)^(B26-1)   <- as written in B33  fmt #,##0
        values: B=9302286.708
[34] A="Period 2 – running at scale"
[35] A="Impact period 2 begins on year ___ [previous period end +1]" | J="Year"
    B  =B27+1   <- as written in B35  fmt #,##0
        values: B=11
[36] A="Impact period 2 ends on year ___ OR "ongoing" [suggest: 15]" | C="LogNormal" | J="Year"
    B,D:E  entered values: B=16, D=8, E=35
    K:L  entered values: K=18.50456556, L=16.73320053  fmt 0.00
    F:I  EMPTY (no value, no formula)
[37] A="Annual number of people reached in period 2" | J="People"
    B  =B30   <- as written in B37  fmt #,##0
        values: B=1963292.218
[38] A="Total people reached for a year over period 2, NPV, for costs" [note] | J="People"
    B  =IF(B36="ongoing", B37/B$21, B37*((1-(1-B$21)^B36))/(B$21)) - B37*((1-(1-B$21)^(B35-1)))/(B$21)   <- as written in B38  fmt #,##0
        values: B=7972610.943
[39] A="Total people reached for a year over period 2, NPV, for impacts" [note] | J="People"
    B  =IF(B36="ongoing", B37/B$22, B37*((1-(1-B$22)^B36))/(B$22)) - B37*((1-(1-B$22)^(B35-1)))/(B$22)   <- as written in B39  fmt #,##0
        values: B=8607664.87
[41] A="Total reach"
[42] A="Total people reached, NPV, for costs" [note] | J="People"
    B  =B32+B38   <- as written in B42  fmt #,##0
        values: B=16946284.82
[43] A="Total people reached, NPV, for impacts" [note] | J="People"
    B  =B33+B39   <- as written in B43  fmt #,##0
        values: B=17909951.58
[45] A="Costs"
[46] A="Key assumptions / data"
[47] A="Discount rate, for costs [keep fixed in all CEAs]" | C="LogNormal" | J="%"
    B,D:E  entered values: B=0.04, D=0.03, E=0.05  fmt 0.0%
    K:L  entered values: K=0.03919949961, L=0.03872983346  fmt 0.00
    F:I  EMPTY (no value, no formula)
[48] A="Participants in groups per 1000 in population" | C="PERT" | N="This needs to be high enough to ensure that >30% of pregnant women in the population attend, but the more non pregnant people attend the higher the costs are without the benefits increasing" | O="Based on birth rate 37 people from 1000 would give birth each year. We'd want at least that many people to have any hope of reaching 30% of pregnant women, plus perhaps 2x more who are trying/thinking about getting pregnant"
    B,F:G  entered values: B=100, F=25, G=100
    D,H  entered values: D=25, H=187.4402581  fmt #,##0
    E  =40000000/B16*1000   <- as written in E48  fmt #,##0
        values: E=187.4402581
    K:L  entered values: K=#N/A, L=#N/A  fmt 0.00
[50] A="1. FIXED CHARITY COSTS (e.g. HQ costs)"
[51] A="Period 1 – initial scaling" | N="This section assumes a linear increase in fixed costs during the scaling period"
[52] A="Cost period 1 begins in year __ [fixed]" | J="Year"
    B  entered values: B=1  fmt #,##0
[53] A="Cost period 1 ends in year __ [suggest: 2-5; min: 2]" | C="LogNormal" | J="Year" | N="Period inclusive of this year"
    B,D:E  entered values: B=3, D=2, E=5  fmt #,##0
    K:L  entered values: K=3.287330541, L=3.16227766  fmt 0.00
    F:I  EMPTY (no value, no formula)
[54] A="Costs at period 1 start [fixed, based on CE grant sizes]" | C="LogNormal" | J="$"
    B,D:E  entered values: B=130000, D=100000, E=170000  fmt [$$]#,##0
    K:L  entered values: K=132090.9587, L=130384.0481  fmt 0
    F:I  EMPTY (no value, no formula)
[55] A="Costs at period 1 end [default: $250,000]" | C="LogNormal" | J="$" | N="Low confidence. 2 co-founders, 1/2 ops people.. flights, software and other fixed costs (no office costs -- assuming the charity is fully remote / using the CE office)"
    B,D:E  entered values: B=250000, D=175000, E=350000  fmt [$$]#,##0
    K:L  entered values: K=253041.4311, L=247487.3734  fmt 0.00
    F:I  EMPTY (no value, no formula)
[56] A="Total fixed costs over period 1, NPV" | J="$"
    B  =B60*(1-B$47)^(B52-1)   <- as written in B56  fmt [$$]#,##0
        values: B=542800
[57] A="Increase per year" | J="$"
    B  =(B55-B54)/(B53-B52)   <- as written in B57  fmt [$$]#,##0
        values: B=60000
[58] A="Total length of period" | J="years"
    B  =B53-B52+1   <- as written in B58  fmt #,##0.00
        values: B=3
[59] A="Cumulative discount multiplier over period" | J="%"
    B  =(1-B$47)^B58   <- as written in B59  fmt 0.00%
        values: B=0.884736
[60] A="Total fixed costs of period at starting year of period" | J="$" | N="Formula based on SUM (a+kb)r^k, where k is variable 0→year (C10) and a is base cost (C19) and b is annual addition (C14) and r is the discount rate (C5)"
    B  =((B54*((1-B59)) + B57*((1-B59)/(B$47)-1-(B58-1)*B59)) /(B$47))   <- as written in B60  fmt [$$]#,##0
        values: B=542800
[61] A="Total fixed costs over period, NPV (single line formula version)" | J="$"
    B  =((B54*((1-(1-B$47)^(B53-B52+1))) + ((B55-B54)/(B53-B52))*((1-(1-B$47)^(B53-B52+1))/(B$47)-1-((B53-B52+1)-1)*(1-B$47)^(B53-B52+1))) /(B$47)) *(1-B$171)^(B52-1)   <- as written in B61  fmt [$$]#,##0
        values: B=542800
[62] A="Total fixed costs over period 1, NPV, if not successful" | J="$"
    B  =IF(B$11<B52,0, IF(B$11>B53,B56, ((B54*((1-(1-B$47)^(B$11-B52+1))) + B57*((1-(1-B$47)^(B$11-B52+1))/(B$47)-1-((B$11-B52+1)-1)*(1-B$47)^(B$11-B52+1))) /(B$47)) *(1-B$47)^(B52-1) ))   <- as written in B62  fmt [$$]#,##0
        values: B=312400
[63] A="Period 2 – ongoing costs"
[64] A="Cost period 2 begins in year ___ [previous period end +1]" | J="Year"
    B  =B53+1   <- as written in B64  fmt #,##0
        values: B=4
[65] A="Cost period 2 ends on year ___ OR "ongoing" [suggest: 16]" | J="Year"
    B  =B36   <- as written in B65
        values: B=16
[66] A="Annual fixed costs in this period" | J="$" | O="-"
    B  =B55   <- as written in B66  fmt [$$]#,##0
        values: B=250000
[67] A="Total fixed costs over period 2, NPV" | J="$"
    B  =(IF(B65="ongoing", B66/B$47, B66*((1-(1-B$47)^B65))/(B$47)) - B66*((1-(1-B$47)^(B64-1)))/(B$47)) *(1-B$47)^(B64-1)   <- as written in B67  fmt [$$]#,##0
        values: B=2014616.173
[68] A="Total fixed costs over period 2, NPV, if not successful" | J="$"
    B  =IF(B$11<B64,0,IF(B$11>B65,B67, B66*((1-(1-B$47)^B$11))/(B$47) - B66*((1-(1-B$47)^(B64-1)))/(B$47) )) *(1-B$47)^(B64-1)   <- as written in B68  fmt [$$]#,##0
        values: B=0
[70] A="2. CHARITY TRAINING COSTS FOR FACILITATORS AND SUPERVISORS"
[71] A="Note: There are facilitators who run the PLA groups, supervisors who train and supervise the facilitators, and trainers who train the supervisors. Training happens away from home for supervisors and facilitators so travel stipends are needed for them. Once trained, the supervisors are managed by program managers (who are recruited by the co-founders)"
[72] A="Nigeria currency conversion rate" | J="$/NGN" | N="As of December 21, 2023"
    B  =1212.56/1000000   <- as written in B72
        values: B=0.00121256
[73] A="Recruitment" [note]
[74] A="Recruitment costs per facilitator" | C="LogNormal" | J="$/facilitator" | N="Complete guess for now, but not consequential to total costs"
    B,D:E  entered values: B=10, D=2, E=20  fmt [$$]#,##0
    K:L  entered values: K=8.079673448, L=6.32455532  fmt 0.00
    F:I  EMPTY (no value, no formula)
[75] A="Recruitment costs per supervisor" | C="LogNormal" | J="$/supervisor" | N="Complete guess for now, but not consequential to total costs"
    B,D:E  entered values: B=10, D=2, E=20  fmt [$$]#,##0
    K:L  entered values: K=8.079673448, L=6.32455532  fmt 0.00
    F:I  EMPTY (no value, no formula)
[76] A="Facilitator to Supervisor ratio" | C="LogNormal" | J="facilitators/supervisor" | O="Women and Children First interview"
    B,D:E  entered values: B=12, D=6, E=25
    K:L  entered values: K=13.45562958, L=12.24744871  fmt 0.00
    F:I  EMPTY (no value, no formula)
[77] A="Total recruitment costs per facilitator" | J="$/facilitator"
    B  =B74+B75/B76   <- as written in B77  fmt [$$]#,##0.00
        values: B=10.83333333
[78] A="Trainer costs (They train the supervisors, who train the facilitators)"
[79] A="Days of training per supervisor" | C="LogNormal" | J="trainer day/supervisor" | O="Women and Children First takes 10-12 days."
    B  entered values: B=11  fmt #,##0
    D:E  entered values: D=7, E=18
    K:L  entered values: K=11.69715512, L=11.22497216  fmt 0.00
    F:I  EMPTY (no value, no formula)
[80] A="Trainer salaries" | C="LogNormal" | J="NGN/yr" | N="Health educator' salary average (likely conservative)" | O="https://worldsalaries.com/average-health-educator-salary-in-sierra-leone/"
    B  entered values: B=4681400  fmt #,##0
    D  =B80*0.8   <- as written in D80  (pattern 1 of 2 in this row)  fmt 0
        values: D=3745120
    E  =B80*1.2   <- as written in E80  (pattern 2 of 2 in this row)  fmt 0
        values: E=5617680
    K:L  entered values: K=4621782.57, L=4586816.513  fmt 0.00
    F:I  EMPTY (no value, no formula)
[81] A="Daily cost of trainers" | J="$/trainer day"
    B  =B80*B$72/(365.25*5/7*50/52)   <- as written in B81  fmt [$$]#,##0.00
        values: B=22.62820678
[82] A="Supervisor class size" | C="LogNormal" | J="# supervisors that can be trained at once" | N="Conservative guess. Could do a lot more, but the charity will only need to hire a couple supervisors at a time"
    B  entered values: B=2  fmt #,##0
    D:E  entered values: D=1, E=4
    K:L  entered values: K=2.185668785, L=2  fmt 0.00
    F:I  EMPTY (no value, no formula)
[83] A="Trainer labour cost per supervisor" | J="$/supervisor"
    B  =B79*B81/B82   <- as written in B83  fmt [$$]#,##0.00
        values: B=124.4551373
[84] A="Trainer labour cost per facilitator" | J="$/facilitator"
    B  =B83/B76   <- as written in B84  fmt [$$]#,##0.00
        values: B=10.37126144
[85] A="Stipend costs"
[86] A="Daily food" | C="LogNormal" | J="$/person at training/day" | O="Took MHI's pilot costs in Ghana: 150 GHC for 'the conference package' (which includes breakfast, lunch, snacks, stationary/flipcharts) when training CHWs. I then adjusted for PPP using the 'standard intputs/tools/resources' tab"
    B  entered values: B=10.52  fmt [$$]#,##0.00
    D  =B86*0.5   <- as written in D86  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=5.26
    E  =B86*2   <- as written in E86  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=21.04
    K:L  entered values: K=11.49661781, L=10.52  fmt 0.00
    F:I  EMPTY (no value, no formula)
[87] A="Daily accomodation" | C="LogNormal" | J="$/person at training/day" | N="Note: Cost is for for the number of nights, i.e. #days - 1" | O="Took MHI's pilot costs in Ghana: 200 GHC for accomodation when training CHWs. I then adjusted for PPP using the 'standard intputs/tools/resources' tab"
    B  entered values: B=15.77703704  fmt [$$]#,##0.00
    D  =B87*0.5   <- as written in D87  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=7.888518519
    E  =B87*2   <- as written in E87  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=31.55407407
    K:L  entered values: K=17.24168869, L=15.77703704  fmt 0.00
    F:I  EMPTY (no value, no formula)
[88] A="One-off transport (there and back)" | C="LogNormal" | J="$/person at training/day" | O="Took MHI's pilot costs in Ghana: 270 GHC for transport when training CHWs. I then adjusted for PPP using the 'standard intputs/tools/resources' tab. Lafiya's training costs in Nigeria averaged $20 USD per person, or $14.21 in Nigeria PPP. I used the Ghana value which is slightly higher, for conservatism."
    B  entered values: B=21.29407407  fmt [$$]#,##0.00
    D  =B88*0.5   <- as written in D88  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=10.64703704
    E  =B88*2   <- as written in E88  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=42.58814815
    K:L  entered values: K=23.27089651, L=21.29407407  fmt 0.00
    F:I  EMPTY (no value, no formula)
[89] A="Days of training per facilitator" | C="LogNormal" | J="days/facilitator trained" | O="Women and Children First takes 8 days. This seems like a lot compared to some other CE charities that do training (e.g. Lafiya and MHI both trains CHWs to give FP advice for 2 days, and Vida Plena trains people to be group counsellors for 6 days)"
    B  entered values: B=8  fmt #,##0
    D:E  entered values: D=4, E=16
    K:L  entered values: K=8.74267514, L=8  fmt 0.00
    F:I  EMPTY (no value, no formula)
[90] A="Facilitator class size" | C="LogNormal" | J="# facilitators that can be trained at once" | O="Conservative guess. Vida Plena has classes of 10-12 (max 15)"
    B  entered values: B=10  fmt #,##0
    D:E  entered values: D=5, E=12
    K:L  entered values: K=8.025121948, L=7.745966692  fmt 0.00
    F:I  EMPTY (no value, no formula)
[91] A="People who need stipends per facilitator (during facilitator training)" | J="person at training/facilitator"
    B  =(1+1/B90)   <- as written in B91  fmt #,##0.0
        values: B=1.1
[92] A="Stipend to train a facilitator" | J="$/facilitator" | N="We assume there is no additional stipend for their time, as this is essentially their first X days of salaries work"
    B  =(B86*B89+B87*if(B89>1,B89-1,B89)+B88)*B91   <- as written in B92  fmt [$$]#,##0.00
        values: B=237.4826667
[93] A="People who need stipends per supervisor (during supervisor training)" | J="person at training/supervisor" | N="Trainers don't need stipends as the supervisors come to them"
    B  entered values: B=1  fmt #,##0.0
[94] A="Stipend to train a supervisor" | J="$/supervisor"
    B  =(B86*B79+B87*if(B79>1,B79-1,B79)+B88)*B93   <- as written in B94  fmt [$$]#,##0.00
        values: B=294.7844444
[95] A="Total training stipends per facilitator" | J="$/facilitator"
    B  =B92+B94/B76   <- as written in B95  fmt [$$]#,##0.00
        values: B=262.048037
[96] A="Total"
[97] A="Total recruitment and training costs per facilitator" | J="$/facilitator" | N="Sum different costs in $/facilitator, and there is 1 facilitator/group, therefore $/group cost is same as $/facilitator"
    B  =B77+B84+B95   <- as written in B97  fmt [$$]#,##0.00
        values: B=283.2526318
[99] A="3. CHARITY OPERATING COSTS FOR GROUPS (e.g. facilitator, supervisor and program manager salaries; transport costs, participant recruitment costs)"
[100] A="Running sessions"
[101] A="Venue hire" | J="$/session" | N="Probably zero. Women and Children First pay zero"
    B,D:E  entered values: B=0, D=0.5, E=0  fmt [$$]#,##0.00
    C  EMPTY (no value, no formula)
[102] A="Facilitator costs per session"
[103] A="Facilitator salaries (NGN)" | C="LogNormal" | J="NGN/yr" | N="Average community health worker salary in Nigeria (NGN)" | O="https://worldsalaries.com/average-community-health-worker-salary-in-sierra-leone/"
    B  entered values: B=1235600  fmt #,##0
    D  =B103*0.8   <- as written in D103  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: D=988480
    E  =B103*1.2   <- as written in E103  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: E=1482720
    K:L  entered values: K=1219864.687, L=1210635.81  fmt 0.00
    F:I  EMPTY (no value, no formula)
[104] A="Facilitator salaries (USD)" | J="$/facilitator/yr"
    B  =B103*B72   <- as written in B104  fmt [$$]#,##0
        values: B=1498.239136
[105] A="Facilitator travel per day (hours)" | C="LogNormal" | J="hour/day" | N="WCF advised that the facilitator shouldn't live >1 hour from the group. Assuming they live 0.75 hours on average"
    B  entered values: B=1.5
    D  =B105*0.5   <- as written in D105  (pattern 1 of 2 in this row)
        values: D=0.75
    E  =B105*2   <- as written in E105  (pattern 2 of 2 in this row)
        values: E=3
    K:L  entered values: K=1.639251589, L=1.5  fmt 0.00
    F:I  EMPTY (no value, no formula)
[106] A="Facilitator travel cost per hour" | C="LogNormal" | J="$/hour" | N="Sumproduct of Tables 5 and 6 (for motorcycle, which accounts for ~94% of rural transport)" | O="https://assets.publishing.service.gov.uk/media/5ac4d369ed915d0b7d4a39b4/Mustaphaetal-EcofinSwanseaUni-2018-RuralTransportDiagnosticStudySierraLeone-FinalReport-AfCAP-SLE2108A_180112.compressed.pdf"
    B  =average(0.12*18,0.15*22,0.24*25)   <- as written in B106  (pattern 1 of 3 in this row)  fmt [$$]#,##0.00
        values: B=3.82
    D  =B106*0.5   <- as written in D106  (pattern 2 of 3 in this row)  fmt [$$]#,##0.00
        values: D=1.91
    E  =B106*2   <- as written in E106  (pattern 3 of 3 in this row)  fmt [$$]#,##0.00
        values: E=7.64
    K:L  entered values: K=4.17462738, L=3.82  fmt 0.00
    F:I  EMPTY (no value, no formula)
[107] A="Facilitator travel fares" | J="$/day"
    B  =B106*B105   <- as written in B107  fmt [$$]#,##0.00
        values: B=5.73
[108] A="Facilitator travel expense" | J="$/facilitator/yr" | N="Assuming work 5 days a week, 50 weeks a year"
    B  =B107*365.25*5/7*50/52   <- as written in B108  fmt [$$]#,##0
        values: B=1437.419299
[109] A="How many groups can each facilitator run simultaneously" | J="groups/facilitato" | N="Guess is 1 session a day, because of significant travel time (higher population density will increase this). Assume 5 working days a week, 50 working weeks a year = ~250 sessions a year. If groups meet monthly, this is ~250/12 = ~21 groups. Note: In the meta-analysis, it says "In all trials, variants of a participatory learning and action cycle were tested. Women's group facilitators, all local wo…"
    B  =round(365.25*5/7*50/52/B110,0)   <- as written in B109  fmt 0
        values: B=21
[110] A="Frequency of sessions needed for effect" | C="LogNormal" | J="sessions/group/yr" | N="20 run in Sinha et al."
    B  entered values: B=12
    D  =B110*0.5   <- as written in D110  (pattern 1 of 2 in this row)
        values: D=6
    E  =B110*2   <- as written in E110  (pattern 2 of 2 in this row)
        values: E=24
    K:L  entered values: K=13.11401271, L=12  fmt 0.00
    F:I  EMPTY (no value, no formula)
[111] A="Facilitator cost per session" | J="$/session"
    B  =(B104+B108)/(B109*B110)   <- as written in B111  fmt [$$]#,##0.00
        values: B=11.64943824
[112] A="Supervisor costs per session"
[113] A="Supervisor salary in Nigeria (NGN)" | C="LogNormal" | J="NGN/yr" | O="https://worldsalaries.com/average-program-coordinator-salary-in-sierra-leone/"
    B  entered values: B=2878300  fmt #,##0
    D  =B113*0.8   <- as written in D113  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: D=2302640
    E  =B113*1.2   <- as written in E113  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: E=3453960
    K:L  entered values: K=2841644.972, L=2820146.531  fmt 0.00
    F:I  EMPTY (no value, no formula)
[114] A="Supervisor salary" | J="$/supervisor/yr"
    B  =B113*B$72   <- as written in B114  fmt [$$]#,##0
        values: B=3490.111448
[115] A="Supervisor travel expense" | J="$/supervisor/yr" | N="Assumes the same travel cost for supervisors as facilitators. Supervisors would likely travel further than facilitators to sit-in on sessions (because they cover a larger area that comprises the areas all their facilitators serve), but they'd travel to fewer sessions per month (some of the job could be done remotely)."
    B  =B108   <- as written in B115  fmt [$$]#,##0
        values: B=1437.419299
[116] A="Facilitator to Supervisor ratio" | J="facilitators/supervisor"
    B  =B76   <- as written in B116
        values: B=12
[117] A="Supervisor cost per session" | J="$/session"
    B  =(B114+B115)/(B109*B110)/B116   <- as written in B117  fmt [$$]#,##0.00
        values: B=1.629474454
[118] A="Program manager costs per session"
[119] A="Program manager salary in high-income country (for conservatism)" | C="LogNormal" | J="$/program manager/yr" | O="Rough salary for program managers in high-income countries at a CE charity"
    B  entered values: B=60000  fmt [$$]#,##0
    D:E  entered values: D=44000, E=82500  fmt 0
    K:L  entered values: K=61359.32523, L=60249.48133  fmt 0.00
    F:I  EMPTY (no value, no formula)
[120] A="Supervisor to program manager ratio" | C="LogNormal" | J="supervisors/program manager"
    B  entered values: B=12
    D  =B120*0.5   <- as written in D120  (pattern 1 of 2 in this row)
        values: D=6
    E  =B120*2   <- as written in E120  (pattern 2 of 2 in this row)
        values: E=24
    K:L  entered values: K=13.11401271, L=12  fmt 0.00
    F:I  EMPTY (no value, no formula)
[121] A="Program manager cost per session" | J="$/session" | N="Note that in reality this cost would be 'lumpy', in that as you scale, you would need to hire an entire program manager even if there weren't yet 12 supervisors for them to manage. At first, the co-founders could likely perform this role, meaning that this cost estimate is conservative. The charity could also save a lot of money by hiring in-country program managers at local salaries."
    B  =B119/(B109*B110)/B116/B120   <- as written in B121  fmt [$$]#,##0.00
        values: B=1.653439153
[122] A="Total labour costs per session"
[123] A="Total facilitation cost per session" | J="$/session"
    B  =B111+B117+B121   <- as written in B123  fmt [$$]#,##0.00
        values: B=14.93235184
[124] A="Group size" | C="LogNormal" | J="participants/group" | N="Average of 3 groups in Malawi paper"
    B  =average(29,37,24)   <- as written in B124  (pattern 1 of 2 in this row)  fmt 0
        values: B=30
    D  =B124*0.5   <- as written in D124  (pattern 2 of 2 in this row)
        values: D=15
    E  entered values: E=45
    K:L  entered values: K=27.47040383, L=25.98076211  fmt 0.00
    F:I  EMPTY (no value, no formula)
[125] A="Annual cost of intervention per participant" | J="$/participant/yr"
    B  =(B101+B123)*B110/B124   <- as written in B125  fmt [$$]#,##0.00
        values: B=5.972940737
[127] A="Group participant recruitment and retention"
[128] A="Recruitment cost per group participant per year" | C="PERT" | J="$/participant" | N="Guess. Probably involves door to door recruitment. In practice it's probably an upfront recruitment cost but because we don't know how long the program runs for, I'm modelling it as an annual cost per participant enrolled"
    B,F:H  entered values: B=0.5, F=0.01, G=0.5, H=2  fmt [$$]#,##0.00
    K:L  entered values: K=#N/A, L=#N/A  fmt 0.00
    D:E  EMPTY (no value, no formula)
[130] A="Operating costs for 1 participant for 1 year"
[131] A="Operating costs for 1 participant for 1 year" | J="$/participant/yr"
    B  =B128+B125   <- as written in B131  fmt [$$]#,##0.00
        values: B=6.472940737
[133] A="Total variable costs"
[134] A="Facilitator turnover per year" | C="LogNormal" | J="%/yr"
    B  entered values: B=0.15  fmt 0%
    D:E  entered values: D=0.06, E=0.4  fmt 0.0%
    K  entered values: K=0.1829397585  fmt 0.00
    L  entered values: L=0.1549193338  fmt 0.000
    F:I  EMPTY (no value, no formula)
[135] A="Number of facilitators needed at scale"
    B  =B30*B48/1000/B124/B109   <- as written in B135  fmt #,##0
        values: B=311.6336853
[136] A="Number of facilitators to be trained each year during scaling (ignoring attrition)"
    B  =(B135-B28)/(B27-B26)   <- as written in B136  fmt 0.0
        values: B=31.16336853
[137] A="Number of facilitators trained NPV" | J="facilitators"
    B  =NPV(B21,'Training timelines'!B11:DU11)   <- as written in B137  fmt 0
        values: B=654.880495
[138] A="Training costs, NPV" | J="$"
    B  =B97*B137   <- as written in B138  fmt [$$]#,##0
        values: B=185496.6237
[139] A="Number of participants reached, NPV" | J="participants"
    B  =B42*B48/1000   <- as written in B139  fmt #,##0
        values: B=1694628.482
[140] A="Operating costs of groups, NPV" | J="$"
    B  =B131*B139   <- as written in B140  fmt [$$]#,##0
        values: B=10969229.73
[141] A="Total variable costs, NPV" | J="$"
    B  =B140+B138   <- as written in B141  fmt [$$]#,##0
        values: B=11154726.36
[142] A="Total variable costs, NPV, if not successful [Suggest: $0]" | J="$"
    B  entered values: B=0  fmt [$$]#,##0
[144] A="Sense check: Number of program managers needed at scale"
    B  =roundup(B145/B120,0)   <- as written in B144  fmt #,##0
        values: B=3
[145] A="Sense check: Number of supervisors needed at scale"
    B  =roundup(B146/B116,0)   <- as written in B145  fmt #,##0
        values: B=26
[146] A="Sense check: Number of facilitators needed at scale"
    B  =roundup(B30*B48/1000/B124/B109,0)   <- as written in B146  fmt #,##0
        values: B=312
[147] A="Sense check: Number of groups at scale"
    B  =B30*B48/1000/B124   <- as written in B147  fmt #,##0
        values: B=6544.307392
[148] A="Sense check: Number of participants at scale"
    B  =B30*B48/1000   <- as written in B148  fmt #,##0
        values: B=196329.2218
[150] A="4. TOTAL CHARITY COSTS"
[151] A="Total costs if successful, NPV" | J="$"
    B  =B141+B67+B56   <- as written in B151  fmt [$$]#,##0
        values: B=13712142.53
[152] A="Total costs if not successful, NPV" | J="$"
    B  =B142+B68+B62   <- as written in B152  fmt [$$]#,##0
        values: B=312400
[153] A="Total expected cost per successful charity, NPV" | J="$"
    B  =B151+((1-B10)/B10)*B152   <- as written in B153  fmt [$$]#,##0
        values: B=13746853.64
[154] A="Check: fixed cost % of total"
    B  =(B56+B67)/B153   <- as written in B154  fmt 0.00%
        values: B=0.1860364735
[155] A="Check: training cost % of total"
    B  =B138/B153   <- as written in B155  fmt 0.00%
        values: B=0.01349375126
[156] A="Check: operating cost % of total"
    B  =B140/B153   <- as written in B156  fmt 0.00%
        values: B=0.797944753
[158] A="5. NON-CHARITY COSTS"
[159] A="Costs to government" | J="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[160] A="Costs to other charities" | J="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[162] A="Benefit per member of population covered"
[163] A="Key assumptions / data"
[164] A="Birth rate (national average)" | J="births/population/yr"
    B  =filter('Other data tables'!I:I,'Other data tables'!F:F="Nigeria")/1000   <- Google-only formula recovered from the export wrapper, as in B164; the stored result is all the export keeps
        values: B=0.037117
[165] A="Birth rate adjustment for rural areas" | C="Normal"
    B  entered values: B=0.05  fmt 0%
    D:E  entered values: D=0, E=0.2  fmt 0.0%
    K:L  entered values: K=0.1, L=0.1
    F:J  EMPTY (no value, no formula)
[166] A="Birth rate (rural areas)" | J="births/population/yr"
    B  =B164*(1+B165)   <- as written in B166
        values: B=0.03897285
[167] A="DALYs per maternal life saved" | J="DALY/post-neonatal live saved" | N="Using average DALYs of saving a life of at 15,30 and 45 y.o, weighted 55%:35%:10% to reflect a guess of the distribution of ages that mothers give birth in rural Nigeria" | O="See standard inputs tab. Deferred to GiveWell: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJC4/edit#gid=324518670"
    B  ='Standard inputs tools resourc'!B30*0.55+'Standard inputs tools resourc'!B31*0.35+'Standard inputs tools resourc'!B32*0.1   <- as written in B167  fmt 0.00
        values: B=32.7555
[168] A="DALYs per neonatal life saved" | J="DALY/neonatal live saved" | O="See standard inputs tab. Deferred to GiveWell: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJC4/edit#gid=324518670"
    B  ='Standard inputs tools resourc'!B28   <- as written in B168
        values: B=33.07
[169] A="DALYs per post-neonatal life saved" | J="DALY/post-neonatal live saved" | O="Used ratio of benefits of post-neonatal child life saved to maternal life saved from a GiveWell CEA"
    B  =average('Standard inputs tools resourc'!B28:B29)   <- as written in B169  fmt 0.00
        values: B=34.8
[170] A="DALYs per stillbirth averted" | J="DALY/stillbirth averted saved" | N="Note that from a utilitarian perspective it's pretty hard to defend treating a death 5 minutes before birth as half as bad as a death 5 minutes after birth.." | O="Taken from Givewell moral weights, where they calculated based on donor survey."
    B  entered values: B=14.52173913  fmt 0.00
[171] A="Discount rate, for impacts per person [fixed]" | J="%"
    B  entered values: B=0.014  fmt 0.0%
[172] A="Adjusting baseline rates for worse outcomes in rural areas" [note] | C="Normal" | J="Multiplier" | N="Mortality figures reflect averages across urban and rural areas, but PLA groups are likely to be implemented in rural areas which have higher mortality. This adjustment accounts for this." | O="GiveWell's Urban Rural Mortality adjustment tab here https://docs.google.com/spreadsheets/d/1ubd3-ZmUGNbmquyiSzxRa31E-oP49YmAK4veS1_GFdA/edit#gid=2047751925&range=B7"
    B,D:E  entered values: B=1.07, D=0.95, E=1.19
    K:L  entered values: K=1.07, L=1.07  fmt 0.00
    F:I  EMPTY (no value, no formula)
[174] A="Benefits"
[175] A="Benefits per birth"
[176] A="Maternal benefits"
[177] A="Raw baseline maternal mortality" | J="Deaths per birth" | N="2020 value" | O="https://ourworldindata.org/grapher/maternal-mortality" | P="Was: =917/100000"
    B  =1047/100000   <- as written in B177
        values: B=0.01047
[178] A="Adjusted baseline maternal mortality" | J="Deaths per birth"
    B  =B177*B$172   <- as written in B178  fmt 0.00000
        values: B=0.0112029
[180] A="Effect size: Reduction in maternal mortality" | C="Normal" | J="% reduction" | N="Reduction for groups with >30% of the population's pregnant women attending" | O="Prost et al. 2013"
    B,D:E  entered values: B=0.49, D=0.11, E=0.71  fmt 0%
    K:L  entered values: K=0.41, L=0.41  fmt 0.00
    F:I  EMPTY (no value, no formula)
[181] A="Adjusting effect size for internal validity [Suggest range 0% to -80%, e.g. -40%]" [note] | C="PERT" | J="% change"
    B,D:E  entered values: B=-0.1, D=-0.8, E=0  fmt 0%
    F:H  entered values: F=-0.8, G=-0.1, H=0
    K:L  entered values: K=#N/A, L=#N/A  fmt 0.00
[182] A="Adjusting effect size for external validity [Suggest range +40% to -80%, e.g. -10%]" [note] | C="PERT" | J="% change" | N="Yes, we're looking at a different context to where the studies were done, and the effectiveness will depend heavily on access etc., but (a) you can target places with sufficient access, (b) training healthcare workers instead of volunteers, and opting for full-time vs. part-time facilitators should lead to a larger effect all else equal" | O="Best guess"
    B,D:E  entered values: B=-0.2, D=-0.9, E=0.5  fmt 0%
    F:H  entered values: F=-0.9, G=-0.2, H=0.5
    K:L  entered values: K=#N/A, L=#N/A  fmt 0.00
[183] A="Discounted effect size (for internal & external validity)"
    B  =B180*(1+B$181)*(1+B$182)   <- as written in B183  fmt 0.0%
        values: B=0.3528
[185] A="Maternal lives saved per birth" | J="Lives / birth"
    B  =B178*B183   <- as written in B185  fmt #,##0.0000
        values: B=0.00395238312
[186] A="Maternal lives saved per population" | J="Lives / member of population reached / yr"
    B  =B185*B$166   <- as written in B186  fmt #,##0.0000
        values: B=0.0001540356345
[187] A="Maternal lives saved per 1000 reached" | J="Lives / 1000 member of population reached / yr"
    B  =B186*1000   <- as written in B187  fmt 0.00
        values: B=0.1540356345
[188] A="DALY benefits" | J="DALY per member of population reached / yr"
    B  =B186*B167   <- as written in B188  fmt 0.0000
        values: B=0.005045514225
[190] A="Neonate benefits"
[191] A="Raw baseline neonatal mortality" | J="Deaths per birth" | N="2020 value" | O="https://ourworldindata.org/grapher/neonatal-mortality-wdi?tab=table"
    B  entered values: B=0.035
[192] A="Adjusted baseline neonatal mortality" | J="Deaths per birth"
    B  =B191*B$172   <- as written in B192  fmt 0.0000
        values: B=0.03745
[194] A="Effect size: Reduction in neonatal mortality" | C="Normal" | J="% reduction" | N="Reduction for groups with >30% of the population's pregnant women attending" | O="Prost et al. 2013"
    B,D:E  entered values: B=0.33, D=0.25, E=0.4  fmt 0%
    K:L  entered values: K=0.325, L=0.325  fmt 0.00
    F:I  EMPTY (no value, no formula)
[195] A="Adjusting effect size for internal validity [Suggest range 0% to -80%, e.g. -40%]" [note] | N="Same study. Same validity"
    B  =B181   <- as written in B195  fmt 0%
        values: B=-0.1
[196] A="Adjusting effect size for external validity [Suggest range +40% to -80%, e.g. -10%]" [note] | N="Same study. Same validity"
    B  =B182   <- as written in B196  fmt 0%
        values: B=-0.2
[197] A="Discounted effect size (for internal & external validity)"
    B  =B194*(1+B$195)*(1+B$196)   <- as written in B197  fmt 0.0%
        values: B=0.2376
[199] A="Neonatal lives saved per birth" | J="Lives / birth"
    B  =B192*B197   <- as written in B199  fmt #,##0.0000
        values: B=0.00889812
[200] A="Neonatal lives saved per population" | J="Lives / member of population reached / yr"
    B  =B199*B$166   <- as written in B200  fmt #,##0.0000
        values: B=0.000346785096
[201] A="Neonatal lives saved per 1000 reached" | J="Lives / 1000 member of population reached / yr"
    B  =B200*1000   <- as written in B201  fmt 0.00
        values: B=0.346785096
[202] A="DALY benefits" | J="DALY per member of population reached / yr"
    B  =B200*B168   <- as written in B202  fmt 0.0000
        values: B=0.01146818313
[204] A="Post-neonate benefits (i.e. first 5 year)"
[205] A="Raw baseline post-neonatal mortality" | J="Deaths per birth" | N="2021 value, adjusted to avoid double-counting neonatal deaths" | O="https://ourworldindata.org/grapher/child-mortality-igme?tab=table"
    B  =0.111 -B191   <- as written in B205
        values: B=0.076
[206] A="Adjusted baseline post-neonatal mortality" | J="Deaths per birth"
    B  =B205*B$172   <- as written in B206  fmt 0.0000
        values: B=0.08132
[208] A="Effect size: Reduction in post-neonatal mortality" | C="Normal" | J="% reduction" | O="Heys et al. 2018, Table 3"
    B,D:E  entered values: B=0.27, D=-0.27, E=0.68  fmt 0%
    K:L  entered values: K=0.205, L=0.205  fmt 0.00
    F:I  EMPTY (no value, no formula)
[209] A="Adjusting effect size for internal validity [Suggest range 0% to -80%, e.g. -40%]" [note] | C="Normal" | J="% change" | N="Higher than the Prost meta study because high p-value"
    B,D:E  entered values: B=-0.4, D=-0.8, E=0  fmt 0%
    K:L  entered values: K=-0.4, L=-0.4  fmt 0.00
    F:I  EMPTY (no value, no formula)
[210] A="Adjusting effect size for external validity [Suggest range +40% to -80%, e.g. -10%]" [note] | C="Normal" | J="% change" | N="Higher than the Prost meta study because it's for a specific country (Nepal) vs. a meta-analysis that included at least one other sub-saharan african country"
    B,D:E  entered values: B=-0.4, D=-0.8, E=0  fmt 0%
    K:L  entered values: K=-0.4, L=-0.4  fmt 0.00
    F:I  EMPTY (no value, no formula)
[211] A="Discounted effect size (for internal & external validity)"
    B  =B208*(1+B$209)*(1+B$210)   <- as written in B211  fmt 0.0%
        values: B=0.0972
[213] A="Post-neonatal lives saved per birth" | J="Lives / birth"
    B  =B206*B211   <- as written in B213  fmt #,##0.0000
        values: B=0.007904304
[214] A="Post-neonatal lives saved per population" | J="Lives / member of population reached / yr"
    B  =B213*B$166   <- as written in B214  fmt #,##0.0000
        values: B=0.0003080532541
[215] A="Post-neonatal lives saved per 1000 reached" | J="Lives / 1000 member of population reached / yr"
    B  =B214*1000   <- as written in B215  fmt 0.00
        values: B=0.3080532541
[216] A="DALY benefits" | J="DALY per member of population reached / yr"
    B  =B214*B169   <- as written in B216  fmt 0.0000
        values: B=0.01072025324
[218] A="Prevented stillbirth benefits"
[219] A="Raw baseline stillbirth rate" | J="Deaths per birth" | N="2021 value" | O="https://ourworldindata.org/grapher/stillbirth-rate?tab=table" | P="Was: 0.225"
    B  =22.5/1000   <- as written in B219
        values: B=0.0225
[220] A="Adjusted baseline stillbirth rate" | J="Deaths per birth"
    B  =B219*B$172   <- as written in B220  fmt 0.0000
        values: B=0.024075
[222] A="Effect size: Reduction in stillbirth rate" | J="% reduction" | N="No result was given at the sub-group level, so this value is for all RCTs, including those with <30% participation rate of pregnant women. As such, this value is conservative" | O="Prost et al. 2013"
    B,D:E  entered values: B=0.07, D=-0.05, E=0.18  fmt 0%
    C  EMPTY (no value, no formula)
[223] A="Adjusting effect size for internal validity [Suggest range 0% to -80%, e.g. -40%]" [note] | C="PERT" | N="Bigger discount than for other effects in this study because p>0.05"
    B  =-20%   <- as written in B223  fmt 0%
        values: B=-0.2
    D:E  entered values: D=-0.8, E=0  fmt 0%
    F:H,K:L  entered values: F=-0.8, G=-0.2, H=0, K=#N/A, L=#N/A
[224] A="Adjusting effect size for external validity [Suggest range +40% to -80%, e.g. -10%]" [note] | N="Same study. Same validity"
    B  =B182   <- as written in B224  fmt 0%
        values: B=-0.2
[225] A="Discounted effect size (for internal & external validity)" | N="Added a 50% upward adjustment to account for the fact that this result includes the <30% participation rate RCTs. This is still conservative given that the maternal and neonatal mortality reductions were 113% and 65% higher respectively for the >30% participation rate sub-group relative to the average for all RCTs"
    B  =B222*(1+B$223)*(1+B$224)*1.5   <- as written in B225  fmt 0.0%
        values: B=0.0672
[227] A="Stillbirths averted per birth" | J="Lives / birth"
    B  =B220*B225   <- as written in B227  fmt #,##0.0000
        values: B=0.00161784
[228] A="Stillbirths averted per population" | J="Lives / member of population reached / yr"
    B  =B227*B$166   <- as written in B228  fmt #,##0.0000
        values: B=6.305183564e-05
[229] A="Stillbirths averted per 1000 reached" | J="Lives / 1000 member of population reached / yr"
    B  =B228*1000   <- as written in B229  fmt 0.00
        values: B=0.06305183564
[230] A="DALY benefits" | J="DALY per member of population reached / yr"
    B  =B228*B170   <- as written in B230  fmt 0.0000
        values: B=0.0009156223089
[232] A="Total"
[233] A="Lives saved per population" | J="Lives / member of population reached / yr"
    B  =B186+B200+B214   <- as written in B233  fmt 0.0000
        values: B=0.0008088739847
[234] A="Lives saved per 1000 reached" | J="Lives / 1000 member of population reached / yr"
    B  =B233*1000   <- as written in B234  fmt 0.0000
        values: B=0.8088739847
[235] A="DALY benefits (excluding stillbirths)" | J="DALY per member of population reached / yr"
    B  =B188+B202+B216   <- as written in B235  fmt 0.0000
        values: B=0.0272339506
[236] A="DALY benefits (including stillbirths)" | J="DALY per member of population reached / yr"
    B  =B235+B230   <- as written in B236  fmt 0.0000
        values: B=0.0281495729
[237] A="DALY benefits per 1000 reached (including stillbirths)" | J="DALY per 1000 member of population reached"
    B  =B236*1000   <- as written in B237  fmt 0.00
        values: B=28.1495729
[239] A="Total impact per person per year, in year of intervention (discounted)"
[240] A="Total net health impact per person per year" | J="DALY per member of population reached per year"
    B  =B236   <- as written in B240  fmt #,##0.0000
        values: B=0.0281495729
[242] A="Results"
[243] A="Total net health impact per person per year" | J="DALY per member of population reached per year"
    B  =B240   <- as written in B243  fmt #,##0.0000
        values: B=0.0281495729
[245] A="Charity costs-effectiveness when at scale (steady state, non-discounted)"
[246] A="Number of people reached per year when at scale" | J="People/year"
    B  =B37   <- as written in B246  fmt #,##0
        values: B=1963292.218
[247] A="Number of participants in groups per year when at scale" | J="People/year"
    B  =B246*B$48/1000   <- as written in B247  fmt #,##0
        values: B=196329.2218
[248] A="DALY per year when at scale" | J="DALY/year"
    B  =B246*B243   <- as written in B248  fmt #,##0
        values: B=55265.83741
[249] A="Cost per year when at scale (charity costs only)" | J="$/year"
    B  =B247*B131+B66   <- as written in B249  fmt [$$]#,##0
        values: B=1520827.417
[250] A="Cost effectiveness per year when at scale" | J="$/DALY"
    B  =B249/B248   <- as written in B250  fmt [$$]#,##0.00
        values: B=27.51839995
[251] A="Cost effectiveness per year when at scale" | J="DALY/$1000"
    B  =1000*(1/B250)   <- as written in B251  fmt 0.0
        values: B=36.33932212
[252] A="Cost to save a maternal life at scale" | J="$/life"
    B  =B$249/(B$186*B$246)   <- as written in B252  fmt [$$]#,##0
        values: B=5028.909111
[253] A="Cost to save a child's life at scale" | J="$/life"
    B  =B$249/((B$200+B$214)*B$246)   <- as written in B253  fmt [$$]#,##0
        values: B=1182.935003
[254] A="Cost to save a life at scale (not counting stillbirths)" | J="$/life"
    B  =B$249/((B$186+B$200+B$214)*B$246)   <- as written in B254  fmt [$$]#,##0
        values: B=957.666114
[255] A="Cost to prevent a stillbirth at scale" | J="$/stillbirth"
    B  =B$249/(B$228*B$246)   <- as written in B255  fmt [$$]#,##0
        values: B=12285.62496
[256] A="Cost to save a life at scale (counting stillbirths)" | J="$/life"
    B  =B$249/((B$186+B$200+B$214+B$228)*B$246)   <- as written in B256  fmt [$$]#,##0
        values: B=888.4141145
[258] A="Charity costs-effectiveness NPV"
[259] A="Number of people reached total, NPV" | J="People"
    B  =B$43   <- as written in B259  fmt #,##0
        values: B=17909951.58
[260] A="Number of participants in groups per year when at scale" | J="People/year"
    B  =B259*B$48/1000   <- as written in B260  fmt #,##0
        values: B=1790995.158
[261] A="DALY total, NPV" | J="DALY"
    B  =B$243*B259   <- as written in B261  fmt #,##0
        values: B=504157.4877
[262] A="Cost total, NPV" | J="$"
    B  =B$153   <- as written in B262  fmt [$$]#,##0
        values: B=13746853.64
[263] A="Cost effectiveness ($/DALY)" | J="$/DALY"
    B  =B262/B261   <- as written in B263  fmt [$$]#,##0.00
        values: B=27.266983
[264] A="Cost effectiveness (DALY/$1000)" | C="output" | J="DALY/$1000"
    B  =1000*(1/B263)   <- as written in B264  fmt 0.0
        values: B=36.67439116
[265] A="Cost to save a maternal life" | J="$/life"
    B  =B$262/(B$186*B$259)   <- as written in B265  fmt [$$]#,##0
        values: B=4982.963379
[266] A="Cost to save a child's life" | J="$/life"
    B  =B$262/((B$200+B$214)*B$259)   <- as written in B266  fmt [$$]#,##0
        values: B=1172.127328
[267] A="Cost to save a life (not counting stillbirths)" | J="$/life"
    B  =B$262/((B$186+B$200+B$214)*B$259)   <- as written in B267  fmt [$$]#,##0
        values: B=948.9165683
[268] A="Cost to prevent a stillbirth" | J="$/stillbirth"
    B  =B$262/(B$228*B$259)   <- as written in B268  fmt [$$]#,##0
        values: B=12173.37954
[269] A="Cost to save a life (counting stillbirths)" | J="$/life"
    B  =B$262/((B$186+B$200+B$214+B$228)*B$259)   <- as written in B269  fmt [$$]#,##0
        values: B=880.2972774
[270]
    B  ="Use this box ''B"&CELL("row",B263)&"'' ↑ for Dagger"   <- as written in B270
        values: B=Use this box ''B263'' ↑ for Dagger
[272] A="Charity costs in case where charity is successful"
[273] A="Number of people reached total, NPV" | J="People"
    B  =B$43   <- as written in B273  fmt #,##0
        values: B=17909951.58
[274] A="Number of participants in groups per year when at scale" | J="People/year"
    B  =B273*B$48/1000   <- as written in B274  fmt #,##0
        values: B=1790995.158
[275] A="DALY total, NPV" | J="DALY"
    B  =B$243*B273   <- as written in B275  fmt #,##0
        values: B=504157.4877
[276] A="Cost total of a single successful charity, NPV" | J="$"
    B  =B$151   <- as written in B276  fmt [$$]#,##0
        values: B=13712142.53
[277] A="Cost effectiveness ($/DALY)" | J="$/DALY"
    B  =B276/B275   <- as written in B277  fmt [$$]#,##0.00
        values: B=27.19813326
[278] A="Cost effectiveness (DALY/$1000)" | J="DALY/$1000"
    B  =1000*(1/B277)   <- as written in B278  fmt 0.0
        values: B=36.76722923
[280] A="Charity costs ignoring counterfactuals"
[281] A="Number of people reached total, NPV" | J="People"
    B  =B$42   <- as written in B281  fmt #,##0
        values: B=16946284.82
[282] A="Number of participants in groups per year when at scale" | J="People/year"
    B  =B281*B$48/1000   <- as written in B282  fmt #,##0
        values: B=1694628.482
[283] A="[DALY/$/impact] total, NPV" | J="DALY"
    B  =B$243*B281   <- as written in B283  fmt #,##0
        values: B=477030.68
[284] A="Cost total of a single successful charity, NPV" | J="$"
    B  =B$153   <- as written in B284  fmt [$$]#,##0
        values: B=13746853.64
[285] A="Cost effectiveness ($/DALY)" | J="$/DALY"
    B  =B284/B283   <- as written in B285  fmt [$$]#,##0.00
        values: B=28.81754617
[286] A="Cost effectiveness (DALY/$1000)" | J="DALY/$1000"
    B  =1000*(1/B285)   <- as written in B286  fmt 0.0
        values: B=34.70108087
```
