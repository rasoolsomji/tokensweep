# CEA 2 - Health best buys

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
[2] A="Description of intervention"
[3] A="A policy organization lobbying for aid agencies to fund more global health "best buys". In this specific example we would be lobbying them to fund an SMS vaccine intervention as we already have an in-house cost-effectiveness estimate of the impact of this and it is one of IPA's Best Bets. This lobbying effort will also include funding trips to visit organizations working on SMS vaccine reminders i…" | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
[4] A="Geographic focus:" [note] | I="0. This is very optional." [note]
[5] A="Beneficiary – this CEA models the costs effect and reach per:" [note] | B="[person]" | I="1. Add your best guess 90% confidence intervals." [note]
[6] A="Impact – this CEA models the impact in terms of:" | B="[DALY]" | I="2. Nice but not required if midpoint equals Column B." [note]
[7] I="3. Column K should match formulas in Column B." [note]
[8] I="4. Compare assumptions between spreadsheets." [note]
[9] A="Costs of intervention"
[11] A="1. FIXED COSTS"
[12] A="Fixed costs in [first] year [Suggest: $130,000]" | C="$" | D="Default"
    B,I  entered values: B=145000, I=60000  fmt [$$]#,##0
    J  =IF(I12="","", B12+(B12-I12))   <- as written in J12  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=230000
    K  =IF(($J12-$I12)=0,B12, NORMINV(rand(), AVERAGE($B12,(I12+J12)/2), (($J12-$I12)/(1.96*2))))   <- as written in K12  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=189488.6391
    L  =(I12+J12)/2   <- as written in L12  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=145000
    E:H  EMPTY (no value, no formula)
[13] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$" | D="Default"
    B,I  entered values: B=280000, I=120000  fmt [$$]#,##0
    J  =IF(I13="","", B13+(B13-I13))   <- as written in J13  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=440000
    K  =IF(($J13-$I13)=0,B13, NORMINV(rand(), AVERAGE($B13,(I13+J13)/2), (($J13-$I13)/(1.96*2))))   <- as written in K13  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=311476.3347
    L  =(I13+J13)/2   <- as written in L13  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=280000
    E:H  EMPTY (no value, no formula)
[14] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | C="$" | D="Average grant amount from Open Philanthropy to Government Relations Group which organized study trips to Ghana, Zambia, and Ethiopia for Japanese and Korean policymakers" | E="Open Philanthropy, 2023 Open Philanthropy, 2024"
    B  =AVERAGE(440750/2,250000)   <- as written in B14  fmt [$$]#,##0
        values: B=235187.5
[15] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | D="Policy costs: $50,000 + 5 x median local salary ($59,979)" | E="See NEW median salaries tab"
    B  =50000+(5*'NEW median salaries'!F189)   <- as written in B15  (pattern 1 of 4 in this row)  fmt [$$]#,##0
        values: B=349896.1476
    I  entered values: I=0  fmt [$$]#,##0
    J  =IF(I15="","", B15+(B15-I15))   <- as written in J15  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: J=699792.2952
    K  =IF(($J15-$I15)=0,B15, NORMINV(rand(), AVERAGE($B15,(I15+J15)/2), (($J15-$I15)/(1.96*2))))   <- as written in K15  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=151360.0601
    L  =(I15+J15)/2   <- as written in L15  (pattern 4 of 4 in this row)  fmt [$$]#,##0
        values: L=349896.1476
    C,F:H  EMPTY (no value, no formula)
[17] A="2. VARIABLE CHARITY COSTS"
[18]
    A  ="Cost of intervention per "&$B$5   <- as written in A18  (pattern 1 of 5 in this row)
        values: A=Cost of intervention per [person]
    C  ="$/"&$B$5   <- as written in C18  (pattern 2 of 5 in this row)
        values: C=$/[person]
    J  =IF(I18="","", B18+(B18-I18))   <- as written in J18  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J18-$I18)=0,B18, NORMINV(rand(), AVERAGE($B18,(I18+J18)/2), (($J18-$I18)/(1.96*2))))   <- as written in K18  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=
    L  =(I18+J18)/2   <- as written in L18  (pattern 5 of 5 in this row)  fmt [$$]#,##0
        values: L=0
    B,D:I  EMPTY (no value, no formula)
[19] A="Variable costs per [group] (for staff/training/set-up/etc)" | C="$"
    J  =IF(I19="","", B19+(B19-I19))   <- as written in J19  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J19-$I19)=0,B19, NORMINV(rand(), AVERAGE($B19,(I19+J19)/2), (($J19-$I19)/(1.96*2))))   <- as written in K19  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=
    L  =(I19+J19)/2   <- as written in L19  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
[20]
    A  ="Number of "&$B$5&" reached [by/in] in each [group/etc]"   <- as written in A20  (pattern 1 of 5 in this row)
        values: A=Number of [person] reached [by/in] in ea…
    C  ="$/"&$B$5   <- as written in C20  (pattern 2 of 5 in this row)
        values: C=$/[person]
    J  =IF(I20="","", B20+(B20-I20))   <- as written in J20  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J20-$I20)=0,B20, NORMINV(rand(), AVERAGE($B20,(I20+J20)/2), (($J20-$I20)/(1.96*2))))   <- as written in K20  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=
    L  =(I20+J20)/2   <- as written in L20  (pattern 5 of 5 in this row)  fmt [$$]#,##0
        values: L=0
    B,D:I  EMPTY (no value, no formula)
[21]
    A  ="Total cost per "&$B$5   <- as written in A21  (pattern 1 of 4 in this row)
        values: A=Total cost per [person]
    B,K  =B18+IF(B20="",0,B19/B20)   <- as written in B21  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: B=0, K=0
    C  ="$/"&$B$5   <- as written in C21  (pattern 3 of 4 in this row)
        values: C=$/[person]
    L  =(I21+J21)/2   <- as written in L21  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[25] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[26] A="Total fixed costs" | C="$"
    B  =B12+B14+B15   <- as written in B26  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=730083.6476
    K  =K13   <- as written in K26  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=311476.3347
    L  =(I26+J26)/2   <- as written in L26  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[27] C="$"
    A  ="Total variable cost per "&$B$5   <- as written in A27  (pattern 1 of 3 in this row)
        values: A=Total variable cost per [person]
    B,K  =B21   <- as written in B27  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: B=0, K=0
    L  =(I27+J27)/2   <- as written in L27  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[30]
    A  ="Effects per "&$B$5   <- as written in A30
        values: A=Effects per [person]
[31] A="Key assumptions / data"
[32] A="One year of doubled consumption to DALYs [fixed]" | C="ratio"
    B  =1/2.3   <- as written in B32  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.4347826087
    I  entered values: I=0.1  fmt #,##0.000
    J  =IF(I32="","", B32+(B32-I32))   <- as written in J32  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: J=0.7695652174
    K  =IF(($J32-$I32)=0,B32, NORMINV(rand(), AVERAGE($B32,(I32+J32)/2), (($J32-$I32)/(1.96*2))))   <- as written in K32  (pattern 3 of 4 in this row)  fmt 0.000
        values: K=0.1760240982
    L  =(I32+J32)/2   <- as written in L32  (pattern 4 of 4 in this row)
        values: L=0.4347826087
    D:H  EMPTY (no value, no formula)
[33] A="Discount rate for impacts [1.5% for health, 4% for income/other]" | C="% discounted"
    B,I  entered values: B=0.04, I=0.01  fmt 0.0%
    J  =IF(I33="","", B33+(B33-I33))   <- as written in J33  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.07
    K  =IF(($J33-$I33)=0,B33, NORMINV(rand(), AVERAGE($B33,(I33+J33)/2), (($J33-$I33)/(1.96*2))))   <- as written in K33  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.04863519816
    L  =(I33+J33)/2   <- as written in L33  (pattern 3 of 3 in this row)
        values: L=0.04
    D:H  EMPTY (no value, no formula)
[35] A="Impact of SMS vaccine reminders intervention"
[36] A="Total discounted charity costs for SMS vaccine reminder intervention in Nigeria" | C="$" | D="Total discounted charity costs (not incl. cost of vaccines) from old SMS vaccine reminder CEA" | E="https://docs.google.com/spreadsheets/d/12ypIFzQcw9BCaNXnszpP0mf57DXF1ay7PETuB9QJDxA/edit?gid=924794990#gid=924794990"
    B  entered values: B=6784246  fmt [$$]#,##0
[37] A="Total discounted DALYs averted by SMS vaccine reminder intervention in Nigeria" | C="DALYs" | D="Total discounted DALYs averted from old SMS vaccine reminder CEA" | E="https://docs.google.com/spreadsheets/d/12ypIFzQcw9BCaNXnszpP0mf57DXF1ay7PETuB9QJDxA/edit?gid=924794990#gid=924794990"
    B  entered values: B=164573  fmt #,##0
[38] A="Cost-effectiveness of SMS vaccine reminders intervention - $/DALY" | C="$/DALY"
    B  =B36/B37   <- as written in B38  fmt [$$]#,##0.00
        values: B=41.22332339
[39] A="Cost-effectiveness of SMS vaccine reminders intervention - DALYs/$1000" | C="DALYs/$1000"
    B  =B37/(B36/1000)   <- as written in B39  fmt #,##0.00
        values: B=24.2581121
[40] A="Impact of new program funded - New Zealand"
[41] A="Average aid funding" | C="$" | D="Average grant size to health projects in NZ" | E="See NZ health funding tab"
    B  ='NZ Health Funding'!B353   <- as written in B41  (pattern 1 of 4 in this row)  fmt [$$]#,##0.00
        values: B=2234839.655
    J  =IF(I41="","", B41+(B41-I41))   <- as written in J41  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J41-$I41)=0,B41, NORMINV(rand(), AVERAGE($B41,(I41+J41)/2), (($J41-$I41)/(1.96*2))))   <- as written in K41  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=2234839.655
    L  =(I41+J41)/2   <- as written in L41  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[42] A="Total DALYs from donated amount" | C="DALYs"
    B  =B39*(B41/1000)   <- as written in B42  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=54212.99089
    J  =IF(I42="","", B42+(B42-I42))   <- as written in J42  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J42-$I42)=0,B42, NORMINV(rand(), AVERAGE($B42,(I42+J42)/2), (($J42-$I42)/(1.96*2))))   <- as written in K42  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=54212.99089
    L  =(I42+J42)/2   <- as written in L42  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[43] A="Impact of new program funded - Sweden"
[44] A="Average aid funding" | C="$" | D="Average grant size to health projects in Sweden" | E="See Sweden health funding tab"
    B  ='Sweden Health Funding'!B62   <- as written in B44  (pattern 1 of 4 in this row)  fmt [$$]#,##0.00
        values: B=1704808.146
    J  =IF(I44="","", B44+(B44-I44))   <- as written in J44  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J44-$I44)=0,B44, NORMINV(rand(), AVERAGE($B44,(I44+J44)/2), (($J44-$I44)/(1.96*2))))   <- as written in K44  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=1704808.146
    L  =(I44+J44)/2   <- as written in L44  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[45] A="Total DALYs from donated amount" | C="DALYs"
    B  =$B$39*(B44/1000)   <- as written in B45  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=41355.42712
    J  =IF(I45="","", B45+(B45-I45))   <- as written in J45  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J45-$I45)=0,B45, NORMINV(rand(), AVERAGE($B45,(I45+J45)/2), (($J45-$I45)/(1.96*2))))   <- as written in K45  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=41355.42712
    L  =(I45+J45)/2   <- as written in L45  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[46] A="Impact of new program funded - Australia"
[47] A="Average aid funding" | C="$" | D="Average grant size to health projects in Australia" | E="See Australia health funding tab"
    B  ='Australia Health Funding'!B110   <- as written in B47  (pattern 1 of 4 in this row)  fmt [$$]#,##0.00
        values: B=5534682.528
    J  =IF(I47="","", B47+(B47-I47))   <- as written in J47  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J47-$I47)=0,B47, NORMINV(rand(), AVERAGE($B47,(I47+J47)/2), (($J47-$I47)/(1.96*2))))   <- as written in K47  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=5534682.528
    L  =(I47+J47)/2   <- as written in L47  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[48] A="Total DALYs from donated amount" | C="DALYs"
    B  =$B$39*(B47/1000)   <- as written in B48  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=134260.9492
    J  =IF(I48="","", B48+(B48-I48))   <- as written in J48  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J48-$I48)=0,B48, NORMINV(rand(), AVERAGE($B48,(I48+J48)/2), (($J48-$I48)/(1.96*2))))   <- as written in K48  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=134260.9492
    L  =(I48+J48)/2   <- as written in L48  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[49] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change"
    J  =IF(I49="","", B49+(B49-I49))   <- as written in J49  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J49-$I49)=0,B49, NORMINV(rand(), AVERAGE($B49,(I49+J49)/2), (($J49-$I49)/(1.96*2))))   <- as written in K49  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I49+J49)/2   <- as written in L49  (pattern 3 of 3 in this row)
        values: L=0
[50] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change"
    J  =IF(I50="","", B50+(B50-I50))   <- as written in J50  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J50-$I50)=0,B50, NORMINV(rand(), AVERAGE($B50,(I50+J50)/2), (($J50-$I50)/(1.96*2))))   <- as written in K50  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I50+J50)/2   <- as written in L50  (pattern 3 of 3 in this row)
        values: L=0
[51] A="[Discounted effect size]" | C="DALYs"
    B,K  =B42*(1+B49)*(1+B50)   <- as written in B51  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=54212.99089, K=54212.99089
    L  =(I51+J51)/2   <- as written in L51  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[52] A="[calculation]" | C="count/year"
    L  =(I52+J52)/2   <- as written in L52
        values: L=0
[53] A="[Subheading]"
[54] A="[informed input]" | C="count"
    J  =IF(I54="","", B54+(B54-I54))   <- as written in J54  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J54-$I54)=0,B54, NORMINV(rand(), AVERAGE($B54,(I54+J54)/2), (($J54-$I54)/(1.96*2))))   <- as written in K54  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=
    L  =(I54+J54)/2   <- as written in L54  (pattern 3 of 3 in this row)
        values: L=0
[55] A="[guess input]" | C="% reduction"
    J  =IF(I55="","", B55+(B55-I55))   <- as written in J55  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J55-$I55)=0,B55, NORMINV(rand(), AVERAGE($B55,(I55+J55)/2), (($J55-$I55)/(1.96*2))))   <- as written in K55  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I55+J55)/2   <- as written in L55  (pattern 3 of 3 in this row)
        values: L=0
[56] A="[calculation]" | C="count/year"
    L  =(I56+J56)/2   <- as written in L56
        values: L=0
[57] A="Interim result"
[58]
    A  ="Impact per "&$B$5&" per year"   <- as written in A58  (pattern 1 of 3 in this row)
        values: A=Impact per [person] per year
    K  =K41   <- as written in K58  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=2234839.655
    L  =(I58+J58)/2   <- as written in L58  (pattern 3 of 3 in this row)
        values: L=0
    B:J  EMPTY (no value, no formula)
[59] A="Timing of effect"
[60] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note]
    B  entered values: B=1
    J  =IF(I60="","", B60+(B60-I60))   <- as written in J60  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J60-$I60)=0,B60, NORMINV(rand(), AVERAGE($B60,(I60+J60)/2), (($J60-$I60)/(1.96*2))))   <- as written in K60  (pattern 2 of 3 in this row)
        values: K=1
    L  =(I60+J60)/2   <- as written in L60  (pattern 3 of 3 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[61] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  entered values: B=0
    J  =IF(I61="","", B61+(B61-I61))   <- as written in J61  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J61-$I61)=0,B61, NORMINV(rand(), AVERAGE($B61,(I61+J61)/2), (($J61-$I61)/(1.96*2))))   <- as written in K61  (pattern 2 of 3 in this row)
        values: K=0
    L  =(I61+J61)/2   <- as written in L61  (pattern 3 of 3 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[62]
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A62  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    B,K  =IF(B60="ongoing", B58/B$33, B58*((1-(1-B$33)^B60))/(B$33)) *(1-B$33)^(B61)   <- as written in B62  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=0, K=2234839.655
    L  =(I62+J62)/2   <- as written in L62  (pattern 3 of 3 in this row)
        values: L=0
    C:J  EMPTY (no value, no formula)
[64] A="[Effect 2]"
[65]
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A65  (pattern 1 of 2 in this row)
        values: A=Value of impact in year of intervention …
    L  =(I65+J65)/2   <- as written in L65  (pattern 2 of 2 in this row)
        values: L=0
[67] A="↓ Some useful formulas for combining estimates: hide or delet this section below if not using it ↓"
[68] A="Combining estimates"
[69] A="Weight 1"
    B  entered values: B=0.3  fmt 0%
[70] A="Weight 2"
    B  entered values: B=0.4  fmt 0%
[71] A="Etc"
    B  entered values: B=0.2  fmt 0%
[72] A="Value 1"
    B  entered values: B=99999  fmt #,##0
[73] A="Value 2"
    B  entered values: B=999  fmt #,##0
[74] A="Etc"
    B  entered values: B=9  fmt #,##0
[75] A="Weighted average"
    B  =AVERAGE.WEIGHTED(B72:B74,B69:B71)   <- Google-only formula recovered from the export wrapper, as in B75; the stored result is all the export keeps  fmt #,##0
        values: B=33779
[76] A="Weighted geometric average (alternative version)" [note]
    B  =10^(( B69*LOG10(B72) + B70*LOG(B73) + B71*LOG(B74)) / SUM(B69,B70,B71))   <- as written in B76  fmt #,##0
        values: B=1628.76837
[78] A="Costs/Disbenefits to beneficiaries"
[79]
    A  ="Health disbenefits per "&$B$5&" per year"   <- as written in A79  (pattern 1 of 3 in this row)
        values: A=Health disbenefits per [person] per year
    C  ="DALY/"&$B$5&"/year"""   <- as written in C79  (pattern 2 of 3 in this row)
        values: C=DALY/[person]/year"
    L  =(I79+J79)/2   <- as written in L79  (pattern 3 of 3 in this row)
        values: L=0
    B,D:K  EMPTY (no value, no formula)
[81] A="Total impact per year"
[82] A="Total net [health/consumption] impact per year" | C="DALYs"
    B  =B42   <- as written in B82  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=54212.99089
    K  =K62+K65-K79   <- as written in K82  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=2234839.655
    L  =(I82+J82)/2   <- as written in L82  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[85] A="Reach of intervention"
[87]
    A  ="Number of "&$B$5&"s can reach a year when at scale"   <- as written in A87
        values: A=Number of [person]s can reach a year whe…
[88] A="[Subheading]"
[89] A="[informed input]" | C="count"
    J  =IF(I89="","", B89+(B89-I89))   <- as written in J89  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J89-$I89)=0,B89, NORMINV(rand(), AVERAGE($B89,(I89+J89)/2), (($J89-$I89)/(1.96*2))))   <- as written in K89  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=
    L  =(I89+J89)/2   <- as written in L89  (pattern 3 of 3 in this row)
        values: L=0
[90] A="[guess input]" | C="% reduction"
    J  =IF(I90="","", B90+(B90-I90))   <- as written in J90  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J90-$I90)=0,B90, NORMINV(rand(), AVERAGE($B90,(I90+J90)/2), (($J90-$I90)/(1.96*2))))   <- as written in K90  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I90+J90)/2   <- as written in L90  (pattern 3 of 3 in this row)
        values: L=0
[91] A="[calculation]"
    B,K  =B89*B90   <- as written in B91  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"""   <- as written in C91  (pattern 2 of 3 in this row)
        values: C=[person]s/year"
    L  =(I91+J91)/2   <- as written in L91  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[93]
    A  ="Total number of "&$B$5&"s can reach a year when at scale"   <- as written in A93
        values: A=Total number of [person]s can reach a ye…
[94]
    A  ="Number of "&$B$5&"s reached per year, at scale"   <- as written in A94  (pattern 1 of 4 in this row)
        values: A=Number of [person]s reached per year, at…
    B,K  =B91   <- as written in B94  (pattern 2 of 4 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"""   <- as written in C94  (pattern 3 of 4 in this row)
        values: C=[person]s/year"
    L  =(I94+J94)/2   <- as written in L94  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[97] A="Interim Result 1 – Cost effectiveness, assumes success, ignoring counterfactuals"
[98] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$26+B$27*B99   <- as written in B98  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=730083.6476, K=311476.3347
    L  =(I98+J98)/2   <- as written in L98  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[99] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B,K  =B94   <- as written in B99  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"   <- as written in C99  (pattern 2 of 3 in this row)
        values: C=[person]s/year
    L  =(I99+J99)/2   <- as written in L99  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[100] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B  =B$82   <- as written in B100  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=54212.99089
    C  =$B$6&"/year"   <- as written in C100  (pattern 2 of 4 in this row)
        values: C=[DALY]/year
    K  =K$82*K99   <- as written in K100  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=0
    L  =(I100+J100)/2   <- as written in L100  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[101] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B100/(B98/1000)   <- as written in B101  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=74.25586242, K=0
    C  =$B$6&"/$1000"   <- as written in C101  (pattern 2 of 3 in this row)
        values: C=[DALY]/$1000
    L  =(I101+J101)/2   <- as written in L101  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[102] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B98/B100   <- as written in B102  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=13.46695018
    C  ="$/"&$B$6   <- as written in C102  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[106] A="Tractability & counterfactuals"
[107] A="Probability of success etc"
[108] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%" | D="In our old analysis we estimated that the probability of success for a well-run policy advocacy campaign in this space was 20-30%. We use the lower end here given CEAP's shut down. [Downward adjustment in 2025]" | E="Hilton, 2022"
    B  entered values: B=0.15  fmt 0%
[109] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=2
[110] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0  fmt 0%
[111] A="Counterfactuals due to change happening anyway"
[112] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="Best guess"
    B  entered values: B=0.02  fmt 0%
[113] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B112)),"never")   <- as written in B113  fmt 0.0
        values: B=34.30961849
[114] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B109&"yrs"   <- as written in A114  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B112)^B109   <- as written in B114  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.0396
[115] C="%"
    A  =" In case useful: Total prob. change happens within "&B109&"yrs"   <- as written in A115  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B108)*(1-B112)^B109   <- as written in B115  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.18366
[116] A="Counterfactuals of what they money would have funded otherwise - New Zealand"
[117] A="We look at a random grant of similar size that was made by the New Zealand aid agency to determine the counterfactuals of this aid money. In this case we use a grant to improve rural water supply access in Vanuatu (also see here for stated objectives) as the comparison grant as this is around a similar size to the grants being evaluated here (2,119,264 USD)"
[118] A="Funded amount" | C="$" | D="Funding given to rural water supply access activities in Vanuatu" | E="https://d-portal.org/ctrack.html#view=act&aid=NZ-1-ACT-0001168"
    B  entered values: B=2119264  fmt #,##0.00
[119] A="Cost-effectiveness ($/DALY)" | C="$/DALY" | D="In 2000 (the earliest year they had data for), 79.7% of the rural population in Vanuatu had access to drinking water. This means that there was already existing infrastructure for clean water access at the time this grant was initiated. GiveWell found that "water supply programs can cost $159 per disability-adjusted life-year (DALY) averted when implemented in areas without existing access to wate…" | E="https://washdata.org/data/household#!/table?geo0=country&geo1=VUT https://www.givewell.org/international/technical/programs/water-infrastructure"
    B  entered values: B=1974  fmt #,##0.00
[120] A="DALYs averted by grant" | C="DALYs"
    B  =B118/B119   <- as written in B120  fmt #,##0.00
        values: B=1073.588652
[121] A="Counterfactuals of what they money would have funded otherwise - Sweden"
[122] A="We look at a random grant of similar size that was made by the Swedish aid agency to determine the counterfactuals of this aid money. In this case we use a grant to reduce acute malnutrition in Zambia as the comparison grant as this is around a similar size to the grants being evaluated here (1,886,241 USD)"
[123] A="Funded amount" | C="$" | D="See Sweden health funding tab"
    B  ='Sweden Health Funding'!B17   <- as written in B123  fmt #,##0.00
        values: B=1886240.816
[124] A="Cost-effectiveness ($/DALY)" | C="$/DALY" | D="We modeled CMAM here as we have looked into this previously and can also use Taimaka's CEA" | E="https://docs.google.com/document/d/1IrjS03CHpx1dn4VI4_4CnblSMG3OAEbRXFTSypSF1-8/edit?tab=t.0#heading=h.heb5d7a71d49 https://docs.google.com/spreadsheets/d/16czhbk2xjA1EkhQxebnTV_49cwVC9XYFE23Jal2Yhu4/edit#gid=0"
    B  =AVERAGE(97.1,60.3,208.9,3333.33/35,42,493,48,53,836/20.2)   <- as written in B124  fmt #,##0.00
        values: B=126.5471265
[125] A="DALYs averted by grant" | C="DALYs"
    B  =B123/B124   <- as written in B125  fmt #,##0.00
        values: B=14905.4417
[126] A="Counterfactuals of what they money would have funded otherwise - Australia"
[127] A="We look at a random grant of similar size that was made by the Australian aid agency to determine the counterfactuals of this aid money. In this case we use a grant to the Indo-Pacific Centre for Health Security as the comparison grant as this is around a similar size to the grants being evaluated here (5,032,758 USD)"
[128] A="Funded amount" | C="$" | D="See Sweden health funding tab"
    B  ='Australia Health Funding'!B24   <- as written in B128  fmt #,##0.00
        values: B=5032758
[129] A="Cost-effectiveness ($/DALY)" | C="$/DALY" | D="The description of the project is "The Initiative will work with partner governments, donors and the private sector to prevent outbreaks of emerging infectious diseases, and the growth of drug resistance" - in the health security round we thought that the best AMR ideas are ~$100/DALY so I use that here as a proxy" | E="https://docs.google.com/spreadsheets/d/1rdHjPV4Xtbu1Gy3KTXxZb-uKMsnJtoobrI1ZElFBUI0/edit?gid=1022074541#gid=1022074541 https://d-portal.org/ctrack.html#view=act&aid=AU-5-INM329"
    B  entered values: B=100  fmt #,##0.00
[130] A="DALYs averted by grant" | C="DALYs"
    B  =B128/B129   <- as written in B130  fmt #,##0.00
        values: B=50327.58
[131]
    A  ="Counterfactuals due to treating "&B5&"s who would get treatment anyway"   <- as written in A131
        values: A=Counterfactuals due to treating [person]…
[132] A="Percent reached who would receive treatment if no new charity" | D="← something like this should be in the CEA. Not sure where. This line has not been integrated into calculations yet."
    B  entered values: B=0  fmt 0.0%
[134] A="Interim Result 2 – cost effectiveness incl. probability of success and counterfactuals"
[135] A="New Zealand"
[136] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B137)   <- as written in B136  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=10.48545918
    C  =$B$6&"/$1000"   <- as written in C136  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[137] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =(B98/(B100-B120)*1/(B$108*(1-B$114)))   <- as written in B137  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=95.37016764
    C  ="$/"&$B$6   <- as written in C137  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[138] A="Sweden"
[139] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B140)   <- as written in B139  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=5.219107308
    C  =$B$6&"/$1000"   <- as written in C139  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[140] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =(B26/(B45-B125)*1/(B$108*(1-B$114)))   <- as written in B140  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=191.6036481
    C  ="$/"&$B$6   <- as written in C140  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[141] A="Timing to scale and discounting"
[142] A="This section has not been completed as the cost-effectiveness estimate used for structured pedagogy already has discount rates applied and a timeline mapping of costs and impacts: Lesson plans CEA"
[144] A="Timing for fixed costs"
[145] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
[146] A="Period [1] – scaling costs"
[147] A="Cost period begins in year __ [fixed]" | C="Year"
[148] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
[149] A="Costs at period start" | C="$" | E="-"
    B  =B$12   <- as written in B149  fmt [$$]#,##0
        values: B=145000
[150] A="Costs at period end" | C="$"
    B  =B$13   <- as written in B150  fmt [$$]#,##0
        values: B=280000
[151] A="Step1: Increase per year" | C="$"
    B  =(B150-B149)/(B148-B147)   <- as written in B151  fmt [$$]#,##0
        values: B=#DIV/0!
[152] A="Step2: Total length of period" | C="years"
    B  =B148-B147+1   <- as written in B152  fmt #,##0.00
        values: B=1
[153] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$145)^B152   <- as written in B153  fmt 0.00%
        values: B=1
[154] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B149*((1-B153)) + B151*((1-B153)/(B$145)-1-(B152-1)*B153)) /(B$145))   <- as written in B154  fmt [$$]#,##0
        values: B=#DIV/0!
[155] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B154*(1-B$145)^(B147-1)   <- as written in B155  fmt [$$]#,##0
        values: B=#DIV/0!
[156] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B149*((1-(1-B$145)^(B148-B147+1))) + ((B150-B149)/(B148-B147))*((1-(1-B$145)^(B148-B147+1))/(B$145)-1-((B148-B147+1)-1)*(1-B$145)^(B148-B147+1))) /(B$145)) *(1-B$145)^(B147-1)   <- as written in B156  fmt [$$]#,##0
        values: B=#DIV/0!
[157] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$109<B147,0, IF(B$109>B148,B156, ((B149*((1-(1-B$145)^(B$109-B147+1))) + B151*((1-(1-B$145)^(B$109-B147+1))/(B$145)-1-((B$109-B147+1)-1)*(1-B$145)^(B$109-B147+1))) /(B$145)) *(1-B$145)^(B147-1) ))   <- as written in B157  fmt [$$]#,##0
        values: B=#DIV/0!
[158] A="Period [2] – ongoing costs"
[159] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
[160] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year"
[161] A="Costs each year over period are" | C="$/year"
    B  =B$13   <- as written in B161  fmt [$$]#,##0
        values: B=280000
[162] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B160="ongoing", B161/B$145, B161*((1-(1-B$145)^B160))/(B$145)) - B161*((1-(1-B$145)^(B159-1)))/(B$145))   <- as written in B162  fmt [$$]#,##0
        values: B=#DIV/0!
[163] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$109<B159,0,IF(B$109>=B160,B162, ( B161*((1-(1-B$145)^B$109))/(B$145) - B161*((1-(1-B$145)^(B159-1)))/(B$145) )))   <- as written in B163  fmt [$$]#,##0
        values: B=#DIV/0!
[165] A="Fixed costs: Other – one off costs"
    B  =IF(B$15=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B165  fmt #,##0
        values: B=
[166] A="Costs are spread out starting in year __" | C="Year"
[167] A="Costs are spread out ending in year __" | C="Year"
[168] A="Costs each year over period are"
    B  =B$15/(B167-B166+1)   <- as written in B168  fmt [$$]#,##0
        values: B=349896.1476
[169] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B167="ongoing", B168/B$145, B168*((1-(1-B$145)^B167))/(B$145)) - B168*((1-(1-B$145)^(B166-1)))/(B$145))   <- as written in B169  fmt [$$]#,##0
        values: B=#DIV/0!
[170] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$109<B166,0,IF(B$109>=B167,B169, ( #REF!*((1-(1-B$145)^B$109))/(B$145) - #REF!*((1-(1-B$145)^(B166-1)))/(B$145) )))   <- as written in B170  fmt [$$]#,##0
        values: B=#DIV/0!
[172] A="Timing for impacts and variable costs"
[173] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%"
[174] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%"
[175] A="Effective discount rate, for reach of costs over time" [note]
    B  =B$145   <- as written in B175  fmt 0.0%
        values: B=
[176] A="Effective discount rate, for reach of impacts over time"
[177] A="Period [1] – initial scaling [scale increases each year]"
[178] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
[179] A="Number of people reached in first year of period 1 [suggest: 0]" [note] | C="People"
[180] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
[181] A="Cost in first year of period"
    B  =B179*$B$21   <- as written in B181  fmt [$$]#,##0
        values: B=0
[182] A="Impact in frist year of period"
    B  =B179*B$82   <- as written in B182  fmt #,##0
        values: B=0
[183]
    A  ="Additional "&$B$5&"s reached per year when at scale"   <- as written in A183  (pattern 1 of 3 in this row)
        values: A=Additional [person]s reached per year wh…
    B  =B$94   <- as written in B183  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=0
    C  =$B$5&"/year"   <- as written in C183  (pattern 3 of 3 in this row)
        values: C=[person]/year
[184]
    A  ="Additional "&$B$5&"s reached each year when scaling"   <- as written in A184  (pattern 1 of 3 in this row)
        values: A=Additional [person]s reached each year w…
    B  =(B183-B179)/(B180-B178)   <- as written in B184  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$5&"/year"   <- as written in C184  (pattern 3 of 3 in this row)
        values: C=[person]/year
[185] A="Additional cost each year when scaling" | C="$/year"
    B  =B$27*B184   <- as written in B185  fmt [$$]#,##0
        values: B=#DIV/0!
[186] A="Additional impact each year when scaling"
    B  =B$82*B184   <- as written in B186  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/year"   <- as written in C186  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[187] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B181*((1-(1-B$175)^(B180-B178+1))) + B185*((1-(1-B$175)^(B180-B178+1))/(B$175)-1-((B180-B178+1)-1)*(1-B$175)^(B180-B178+1))) /(B$175)) *(1-B$175)^(B178-1)   <- as written in B187  fmt [$$]#,##0
        values: B=#DIV/0!
[188] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B110* IF(B$109<B178,0, IF(B$109>B180,B187, ((B$27*B179*((1-(1-B$175)^(B$109-B178+1))) + B185*((1-(1-B$175)^(B$109-B178+1))/(B$175)-1-((B$109-B178+1)-1)*(1-B$175)^(B$109-B178+1))) /(B$175)) *(1-B$175)^(B178-1) ))   <- as written in B188  fmt [$$]#,##0
        values: B=#DIV/0!
[189] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B182*((1-(1-B$176)^(B180-B178+1))) + B186*((1-(1-B$176)^(B180-B178+1))/(B$176)-1-((B180-B178+1)-1)*(1-B$176)^(B180-B178+1))) /(B$176)) *(1-B$176)^(B178-1)   <- as written in B189  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C189  (pattern 2 of 2 in this row)
        values: C=[DALY]
[190] A="Period [2] – running at scale [scale is now constant each year]"
[191] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
[192] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  =B$160   <- as written in B192  fmt #,##0
        values: B=
[193] A="Annual number of people reached"
    B  =B$94   <- as written in B193  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$5&"/year"   <- as written in C193  (pattern 2 of 2 in this row)
        values: C=[person]/year
[194] A="Annual cost" | C="$/year"
    B  =B$27*B193   <- as written in B194  fmt [$$]#,##0
        values: B=0
[195] A="Annual Impact"
    B  =B$82*B193   <- as written in B195  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6&"/year"   <- as written in C195  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[196] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B192="ongoing", B194/B$175, B194*((1-(1-B$175)^B192))/(B$175)) - B194*((1-(1-B$175)^(B191-1)))/(B$175))   <- as written in B196  fmt [$$]#,##0
        values: B=#DIV/0!
[197] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$110* IF(B$109<B191,0,IF(B$109>=B192,B196, ( B194*((1-(1-B$175)^B$109))/(B$175) - B194*((1-(1-B$175)^(B191-1)))/(B$175) ) ))   <- as written in B197  fmt [$$]#,##0
        values: B=#DIV/0!
[198] A="NPV of impact over period [assumes steady]"
    B  =(IF(B192="ongoing", B195/B$176, B195*((1-(1-B$176)^B192))/(B$176)) - B195*((1-(1-B$176)^(B191-1)))/(B$176))   <- as written in B198  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C198  (pattern 2 of 2 in this row)
        values: C=[DALY]
[199] A="Total vairable costs"
[200] A="Total NPV of variable costs over period"
    B  =B$187+B$196   <- as written in B200  fmt [$$]#,##0
        values: B=#DIV/0!
[203] A="Total discounted costs accounting for chance of success"
[204] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$156+B$169+B$162+B$187+B$196   <- as written in B204  fmt [$$]#,##0
        values: B=#DIV/0!
[205] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$157+B$170+B$163+B$188+B$197   <- as written in B205  fmt [$$]#,##0
        values: B=#DIV/0!
[206] A="Total expected cost per successful charity" | C="$"
    B  =B204+((1-B$108)/B$108)*B205   <- as written in B206  fmt [$$]#,##0
        values: B=#DIV/0!
[208] A="Total discounted costs and impact over time"
[209] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B206   <- as written in B209  fmt #,##0
        values: B=#DIV/0!
[210] A="Total impact, NPV"
    B  =B$189+B$198   <- as written in B210  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C210  (pattern 2 of 2 in this row)
        values: C=[DALY]
[214] A="[OPTIONAL] Costs/savings to governments and other charities"
[215] A="↓ Hidden by default but reveal if you want to use ↓"
[216] A="1. KEY ASSUMPTIONS" [note]
[217] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[218] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[219] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[220] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[222] A="2. NON-CHARITY COSTS" [note]
[223] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[224] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[225] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$5&" per year"   <- as written in A225
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[227] A="3. NON-CHARITY COSTS TIMING"
[228] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[229] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B223*(1-B$145)^(B228-1)   <- as written in B229  fmt [$$]#,##0
        values: B=0
[230] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[231] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B192   <- as written in B231  fmt #,##0
        values: B=
[232] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B231="ongoing", B224/B$145, B224*((1-(1-B$145)^B231))/(B$145)) - B224*((1-(1-B$145)^(B230-1)))/(B$145))   <- as written in B232  fmt [$$]#,##0
        values: B=#DIV/0!
[233] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$5&" per year"   <- as written in A233
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[234] A="Total variable costs (discounted)" [note] | C="$"
    B  =B225/B$27*B$200*(1-B$175)^B233   <- as written in B234  fmt [$$]#,##0
        values: B=#DIV/0!
[235] A="Total non-charity costs"
    B  =B234+B232+B229   <- as written in B235  fmt [$$]#,##0
        values: B=#DIV/0!
[237] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[238] A="Would this money have been spent anyway?" | B="Yes/no"
[239]
    A:B  =A112   <- as written in A239  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0.02
[240]
    A:B  =A113   <- as written in A240
        values: A=In case useful: Number yrs until 50%+ ch…, B=34.30961849
[241] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[243] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B110/2   <- as written in B243  fmt 0%
        values: B=0
[244] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B243*B235   <- as written in B244  fmt [$$]#,##0
        values: B=#DIV/0!
[245] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B235+((1-B$108)/B$108)*B244   <- as written in B245  fmt [$$]#,##0
        values: B=#DIV/0!
[247] A="5. RESULTS"
[248] A="Average consumption in country/location" | C="$"
    B  =(B219*(10^9)*B220)/(B218*(10^6))   <- as written in B248  fmt [$$]#,##0
        values: B=#DIV/0!
[249] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B235*B217/(B218*(10^6))   <- as written in B249  fmt [$$]#,##0.00
        values: B=#DIV/0!
[250] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B249/B248))/ln(2)   <- as written in B250  fmt 0.00000
        values: B=#DIV/0!
[251] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B250*(B218*10^6)   <- as written in B251  fmt 0
        values: B=#DIV/0!
[252] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B251*B$32   <- as written in B252  fmt 0
        values: B=#DIV/0!
[253]
    A  =$B$6&" total cost/benefit"   <- as written in A253  (pattern 1 of 3 in this row)
        values: A=[DALY] total cost/benefit
    B  =IF(C253="[DALY]",B252,IF(C253="[Consumption doublings]",B251,"please fill"))   <- as written in B253  (pattern 2 of 3 in this row)  fmt 0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C253  (pattern 3 of 3 in this row)
        values: C=[DALY]
[254] A="↑ Hidden by default but reveal if you want to use ↑"
[257] A="Results"
[260] A="Timeline check"
[261] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[263] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$261=$B$147,$B$149,IF(C$261>$B$147,IF($B$148>=C$261,B263+$B$151,0),0))   <- as written in C263  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$261=$B$147,$B$149,IF(M$261>$B$147,IF($B$148>=M$261,H263+$B$151,0),0))   <- as written in M263  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$261=$B$147,$B$149,IF(AK$261>$B$147,IF($B$148>=AK$261,AI263+$B$151,0),0))   <- as written in AK263  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[264] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$261>=$B$159,IF(C$261<=$B$160,$B$161,0),0)   <- as written in C264  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[265] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$261>=$B$166,IF(C$261<=$B$167,$B$168,0),0)   <- as written in C265  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[266] A="Total fixed costs"
    B:H,M:AK  =SUM(B263:B265)   <- as written in B266  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[267] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$261=$B$178,$B$181,IF(C$261>$B$178,IF($B$180>=C$261,B267+$B$185,0),0))   <- as written in C267  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$261=$B$178,$B$181,IF(M$261>$B$178,IF($B$180>=M$261,H267+$B$185,0),0))   <- as written in M267  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$261=$B$178,$B$181,IF(AK$261>$B$178,IF($B$180>=AK$261,AI267+$B$185,0),0))   <- as written in AK267  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[268] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$261>=$B$191,IF(C$261<=$B$192,$B$194,0),0)   <- as written in C268  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[269] A="Total Variable costs"
    B:H,M:AK  =SUM(B267:B268)   <- as written in B269  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[270] A="Total costs"
    B:H,M:AK  =B266+B269   <- as written in B270  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[271] A="Total costs (if successful) discounted"
    B  =B266 + B269   <- as written in B271  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C266*(1-$B$145)^(C$261-1) + C269*(1-$B$175)^(C$261-1)   <- as written in C271  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK266/$B$145*(1-$B$145)^(AK$261-1) + AK269/$B$145*(1-$B$175)^(AK$261-1)   <- as written in AK271  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[272] A="NPV total costs, if charity successful"
    B  =SUM(B271:AK271)   <- as written in B272  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  =IF(ROUND(B272,0)=ROUND(B204,0),"$","ERROR please check formulas are corect")   <- as written in C272  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[274] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B261>$B$109,0,B266)   <- as written in B274  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[275] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$261>$B$109,0,$B$110*B269)   <- as written in B275  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[276] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B274:B275)   <- as written in B276  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[277] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B274*(1-$B$145)^(B$261-1) + B275*(1-$B$175)^(B$261-1)   <- as written in B277  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK274/$B$145*(1-$B$145)^(AK$261-1) + AK275/$B$175*(1-$B$175)^(AK$261-1)   <- as written in AK277  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[278] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B277:AG277)   <- as written in B278  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0
    C  =IF(ROUND(B278,0)=ROUND(B205,0),"$","ERROR please check formulas are corect")   <- as written in C278  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[280] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$261=$B$178,$B$182,IF(C$261>$B$178,IF($B$180>=C$261,B280+$B$186,0),0))   <- as written in C280  (pattern 1 of 2 in this row)
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$261=$B$178,$B$182,IF(M$261>$B$178,IF($B$180>=M$261,H280+$B$186,0),0))   <- as written in M280  (pattern 2 of 2 in this row)
        values: M=0
    I:L  EMPTY (no value, no formula)
[281] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$261>=$B$191,IF(C$261<=$B$192,$B$195,0),0)   <- as written in C281
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[282] A="Total impact"
    B:H,M:AK  =SUM(B280:B281)   <- as written in B282
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[283] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C282*(1-$B$176)^(C$261-1)   <- as written in C283  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK282/$B$176*(1-$B$176)^(AK$261-1)   <- as written in AK283  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[284] A="Total impact, NPV"
    B  =SUM(B283:AG283)   <- as written in B284  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =IF(ROUND(B284,0)=ROUND(B210,0),$B$6,"ERROR please check formulas are corect")   <- as written in C284  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[287] A="Result 3 – cost effectiveness, assume sucess"
[288] A="R3: Total cost, assume success" | C="$"
    B  =B$272   <- as written in B288  fmt [$$]#,##0
        values: B=#DIV/0!
[289] A="R3: Total reach of charity, assume success (not discounted)"
    B  =SUM(B$269:AG$269)/B$27   <- as written in B289  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$5&" reached"   <- as written in C289  (pattern 2 of 2 in this row)
        values: C=[person] reached
[290] A="R3: Total impact, assume success"
    B  =B$284   <- as written in B290  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C290  (pattern 2 of 2 in this row)
        values: C=[DALY]
[291] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =B290/(B288/1000)   <- as written in B291  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C291  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[292] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B288/B290   <- as written in B292  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C292  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[295] A="Cost effectiveness FINAL RESULT"
[296] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$272+((1-B$108)/B$108)*B$278   <- as written in B296  fmt [$$]#,##0
        values: B=#DIV/0!
[297] A="R4: Total impact"
    B  =B$284   <- as written in B297  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C297  (pattern 2 of 2 in this row)
        values: C=[DALY]
[298] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B297/(B296/1000)   <- as written in B298  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C298  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[299] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B296/B297   <- as written in B299  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C299  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[300] A="Australia"
[301] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B302)   <- as written in B301  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=16.5617203
    C  =$B$6&"/$1000"   <- as written in C301  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[302] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =(B26/(B48-B130)*1/(B$108*(1-B$114)))   <- as written in B302  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=60.38020096
    C  ="$/"&$B$6   <- as written in C302  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[303] A="DISBENEFITS MODEL (Preferred)"
[304] A="R5: Total cost (per successful charity)" | C="$"
    B  =B296   <- as written in B304  fmt [$$]#,##0
        values: B=#DIV/0!
[305] A="R5: Total impact, inc benefits/disbenefits of gov costs etc"
    B  =B297+B$253   <- as written in B305  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C305  (pattern 2 of 2 in this row)
        values: C=[DALY]
[306] A="R5: Cost effectiveness per year (Impact/$1000)"
    B  =B305/(B304/1000)   <- as written in B306  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C306  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[307] A="R5: Cost effectiveness per year ($/Impact)"
    B  =B304/B305   <- as written in B307  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C307  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[309] A="NEGATIVE COSTS MODEL (Alternative)"
[310] A="R6: Total cost, inc gov costs (reduced)" | C="$"
    B  =B296+B217*B245   <- as written in B310  fmt [$$]#,##0
        values: B=#DIV/0!
[311] A="R6: Total impact"
    B  =B297   <- as written in B311  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C311  (pattern 2 of 2 in this row)
        values: C=[DALY]
[312] A="R6: Cost effectiveness per year (Impact/$1000)"
    B  =B311/(B310/1000)   <- as written in B312  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C312  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[313] A="R6: Cost effectiveness per year ($/Impact)"
    B  =B310/B311   <- as written in B313  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C313  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
```
