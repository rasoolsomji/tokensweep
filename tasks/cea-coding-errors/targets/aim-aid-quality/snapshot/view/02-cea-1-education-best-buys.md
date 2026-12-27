# CEA 1 - Education best buys

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
[2] A="Description of intervention"
[3] A="A policy organization lobbying for aid agencies to fund more education "best buys". In this specific example we would be lobbying them to fund a structured pedagogy intervention as we already have an in-house cost-effectiveness estimate of the impact of this and it is one of the World Bank's smart buys in education. This lobbying effort will also include funding trips to visit organizations workin…" | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
[4] A="Geographic focus:" [note] | I="0. This is very optional." [note]
[5] A="Beneficiary – this CEA models the costs effect and reach per:" [note] | B="[person]" | I="1. Add your best guess 90% confidence intervals." [note]
[6] A="Impact – this CEA models the impact in terms of:" | B="[DALY]" | I="2. Nice but not required if midpoint equals Column B." [note]
[7] I="3. Column K should match formulas in Column B." [note]
[8] I="4. Compare assumptions between spreadsheets." [note]
[9] A="Costs of intervention"
[11] A="1. FIXED COSTS"
[12] A="Fixed costs in [first] year [Suggest: $130,000]" | C="$" | D="Default value - Based on a rounded average seed grant in 2025"
    B,I  entered values: B=145000, I=60000  fmt [$$]#,##0
    J  =IF(I12="","", B12+(B12-I12))   <- as written in J12  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=230000
    K  =IF(($J12-$I12)=0,B12, NORMINV(rand(), AVERAGE($B12,(I12+J12)/2), (($J12-$I12)/(1.96*2))))   <- as written in K12  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=118048.7405
    L  =(I12+J12)/2   <- as written in L12  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=145000
    E:H  EMPTY (no value, no formula)
[13] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$" | D="Default"
    B,I  entered values: B=280000, I=120000  fmt [$$]#,##0
    J  =IF(I13="","", B13+(B13-I13))   <- as written in J13  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=440000
    K  =IF(($J13-$I13)=0,B13, NORMINV(rand(), AVERAGE($B13,(I13+J13)/2), (($J13-$I13)/(1.96*2))))   <- as written in K13  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=319977.8606
    L  =(I13+J13)/2   <- as written in L13  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=280000
    E:H  EMPTY (no value, no formula)
[14] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | C="$" | D="Average grant amount from Open Philanthropy to Government Relations Group which organized study trips to Ghana, Zambia, and Ethiopia for Japanese and Korean policymakers" | E="Open Philanthropy, 2023 Open Philanthropy, 2024"
    B  =AVERAGE(440750/2,250000)   <- as written in B14  (pattern 1 of 4 in this row)  fmt [$$]#,##0
        values: B=235187.5
    I  entered values: I=0  fmt [$$]#,##0
    J  =IF(I14="","", B14+(B14-I14))   <- as written in J14  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: J=470375
    K  =IF(($J14-$I14)=0,B14, NORMINV(rand(), AVERAGE($B14,(I14+J14)/2), (($J14-$I14)/(1.96*2))))   <- as written in K14  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=235343.4251
    L  =(I14+J14)/2   <- as written in L14  (pattern 4 of 4 in this row)  fmt [$$]#,##0
        values: L=235187.5
    F:H  EMPTY (no value, no formula)
[15] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | D="Policy costs: $50,000 + 5 x median local salary ($59,979)" | E="See NEW median salaries tab"
    B  =50000+(5*'NEW median salaries'!F189)   <- as written in B15  fmt [$$]#,##0
        values: B=349896.1476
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
        values: K=319977.8606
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
        values: K=0.5223206339
    L  =(I32+J32)/2   <- as written in L32  (pattern 4 of 4 in this row)
        values: L=0.4347826087
    D:H  EMPTY (no value, no formula)
[33] A="Discount rate for impacts [1.5% for health, 4% for income/other]" | C="% discounted"
    B,I  entered values: B=0.04, I=0.01  fmt 0.0%
    J  =IF(I33="","", B33+(B33-I33))   <- as written in J33  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.07
    K  =IF(($J33-$I33)=0,B33, NORMINV(rand(), AVERAGE($B33,(I33+J33)/2), (($J33-$I33)/(1.96*2))))   <- as written in K33  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.01495051394
    L  =(I33+J33)/2   <- as written in L33  (pattern 3 of 3 in this row)
        values: L=0.04
    D:H  EMPTY (no value, no formula)
[35] A="Impact of structured pedagogy intervention"
[36] A="Cost-effectiveness of structured pedagogy intervention" | C="DALYs/$1000" | D="Average cost-effectiveness of structured pedagogy intervention in Rwanda and SSA" | E="https://docs.google.com/spreadsheets/d/1qp0I0djz4P3lFmQXKjkBtRi2ECpNEkLMX_0bfcx80gM/edit?gid=621551329#gid=621551329"
    B  =AVERAGE(16.65,20.86)   <- as written in B36  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=18.755
    J  =IF(I36="","", B36+(B36-I36))   <- as written in J36  (pattern 2 of 4 in this row)  fmt 0%
        values: J=
    K  =IF(($J36-$I36)=0,B36, NORMINV(rand(), AVERAGE($B36,(I36+J36)/2), (($J36-$I36)/(1.96*2))))   <- as written in K36  (pattern 3 of 4 in this row)  fmt 0%
        values: K=18.755
    L  =(I36+J36)/2   <- as written in L36  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[37] A="Impact of new program funded - New Zealand"
[38] A="Average aid funding" | C="$" | D="Average grant size to education projects in NZ" | E="See NZ education funding tab"
    B  ='NZ Education Funding'!B370   <- as written in B38  (pattern 1 of 4 in this row)  fmt [$$]#,##0.00
        values: B=2763125.378
    J  =IF(I38="","", B38+(B38-I38))   <- as written in J38  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J38-$I38)=0,B38, NORMINV(rand(), AVERAGE($B38,(I38+J38)/2), (($J38-$I38)/(1.96*2))))   <- as written in K38  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=2763125.378
    L  =(I38+J38)/2   <- as written in L38  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[39] A="Total DALYs from donated amount" | C="DALYs"
    B  =B36*(B38/1000)   <- as written in B39  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=51822.41646
    J  =IF(I39="","", B39+(B39-I39))   <- as written in J39  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J39-$I39)=0,B39, NORMINV(rand(), AVERAGE($B39,(I39+J39)/2), (($J39-$I39)/(1.96*2))))   <- as written in K39  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=51822.41646
    L  =(I39+J39)/2   <- as written in L39  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[40] A="Impact of new program funded - Sweden"
[41] A="Average aid funding" | C="$" | D="Average grant size to education projects in Sweden" | E="See Sweden education funding tab"
    B  ='Sweden Education Funding'!B44   <- as written in B41  (pattern 1 of 4 in this row)  fmt [$$]#,##0.00
        values: B=1712581.54
    J  =IF(I41="","", B41+(B41-I41))   <- as written in J41  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J41-$I41)=0,B41, NORMINV(rand(), AVERAGE($B41,(I41+J41)/2), (($J41-$I41)/(1.96*2))))   <- as written in K41  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=1712581.54
    L  =(I41+J41)/2   <- as written in L41  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[42] A="Total DALYs from donated amount" | C="DALYs"
    B  =$B$36*(B41/1000)   <- as written in B42  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=32119.46679
    J  =IF(I42="","", B42+(B42-I42))   <- as written in J42  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J42-$I42)=0,B42, NORMINV(rand(), AVERAGE($B42,(I42+J42)/2), (($J42-$I42)/(1.96*2))))   <- as written in K42  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=32119.46679
    L  =(I42+J42)/2   <- as written in L42  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[43] A="Impact of new program funded - Australia"
[44] A="Average aid funding" | C="$" | D="Average grant size to education projects in Australia" | E="See Australia education funding tab"
    B  ='Australia Education Funding'!B107   <- as written in B44  (pattern 1 of 4 in this row)  fmt [$$]#,##0.00
        values: B=3361829.99
    J  =IF(I44="","", B44+(B44-I44))   <- as written in J44  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J44-$I44)=0,B44, NORMINV(rand(), AVERAGE($B44,(I44+J44)/2), (($J44-$I44)/(1.96*2))))   <- as written in K44  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=3361829.99
    L  =(I44+J44)/2   <- as written in L44  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[45] A="Total DALYs from donated amount" | C="DALYs"
    B  =$B$36*(B44/1000)   <- as written in B45  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=63051.12147
    J  =IF(I45="","", B45+(B45-I45))   <- as written in J45  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J45-$I45)=0,B45, NORMINV(rand(), AVERAGE($B45,(I45+J45)/2), (($J45-$I45)/(1.96*2))))   <- as written in K45  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=63051.12147
    L  =(I45+J45)/2   <- as written in L45  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[46] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change"
    J  =IF(I46="","", B46+(B46-I46))   <- as written in J46  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J46-$I46)=0,B46, NORMINV(rand(), AVERAGE($B46,(I46+J46)/2), (($J46-$I46)/(1.96*2))))   <- as written in K46  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I46+J46)/2   <- as written in L46  (pattern 3 of 3 in this row)
        values: L=0
[47] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change"
    J  =IF(I47="","", B47+(B47-I47))   <- as written in J47  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J47-$I47)=0,B47, NORMINV(rand(), AVERAGE($B47,(I47+J47)/2), (($J47-$I47)/(1.96*2))))   <- as written in K47  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I47+J47)/2   <- as written in L47  (pattern 3 of 3 in this row)
        values: L=0
[48] A="[Discounted effect size]" | C="DALYs"
    B,K  =B39*(1+B46)*(1+B47)   <- as written in B48  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=51822.41646, K=51822.41646
    L  =(I48+J48)/2   <- as written in L48  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[49] A="[calculation]" | C="count/year"
    L  =(I49+J49)/2   <- as written in L49
        values: L=0
[50] A="[Subheading]"
[51] A="[informed input]" | C="count"
    J  =IF(I51="","", B51+(B51-I51))   <- as written in J51  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J51-$I51)=0,B51, NORMINV(rand(), AVERAGE($B51,(I51+J51)/2), (($J51-$I51)/(1.96*2))))   <- as written in K51  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=
    L  =(I51+J51)/2   <- as written in L51  (pattern 3 of 3 in this row)
        values: L=0
[52] A="[guess input]" | C="% reduction"
    J  =IF(I52="","", B52+(B52-I52))   <- as written in J52  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J52-$I52)=0,B52, NORMINV(rand(), AVERAGE($B52,(I52+J52)/2), (($J52-$I52)/(1.96*2))))   <- as written in K52  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I52+J52)/2   <- as written in L52  (pattern 3 of 3 in this row)
        values: L=0
[53] A="[calculation]" | C="count/year"
    L  =(I53+J53)/2   <- as written in L53
        values: L=0
[54] A="Interim result"
[55]
    A  ="Impact per "&$B$5&" per year"   <- as written in A55  (pattern 1 of 3 in this row)
        values: A=Impact per [person] per year
    K  =K38   <- as written in K55  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=2763125.378
    L  =(I55+J55)/2   <- as written in L55  (pattern 3 of 3 in this row)
        values: L=0
    B:J  EMPTY (no value, no formula)
[56] A="Timing of effect"
[57] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note]
    B  entered values: B=1
    J  =IF(I57="","", B57+(B57-I57))   <- as written in J57  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J57-$I57)=0,B57, NORMINV(rand(), AVERAGE($B57,(I57+J57)/2), (($J57-$I57)/(1.96*2))))   <- as written in K57  (pattern 2 of 3 in this row)
        values: K=1
    L  =(I57+J57)/2   <- as written in L57  (pattern 3 of 3 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[58] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  entered values: B=0
    J  =IF(I58="","", B58+(B58-I58))   <- as written in J58  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J58-$I58)=0,B58, NORMINV(rand(), AVERAGE($B58,(I58+J58)/2), (($J58-$I58)/(1.96*2))))   <- as written in K58  (pattern 2 of 3 in this row)
        values: K=0
    L  =(I58+J58)/2   <- as written in L58  (pattern 3 of 3 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[59]
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A59  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    B,K  =IF(B57="ongoing", B55/B$33, B55*((1-(1-B$33)^B57))/(B$33)) *(1-B$33)^(B58)   <- as written in B59  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=0, K=2763125.378
    L  =(I59+J59)/2   <- as written in L59  (pattern 3 of 3 in this row)
        values: L=0
    C:J  EMPTY (no value, no formula)
[61] A="[Effect 2]"
[62]
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A62  (pattern 1 of 2 in this row)
        values: A=Value of impact in year of intervention …
    L  =(I62+J62)/2   <- as written in L62  (pattern 2 of 2 in this row)
        values: L=0
[64] A="↓ Some useful formulas for combining estimates: hide or delet this section below if not using it ↓"
[65] A="Combining estimates"
[66] A="Weight 1"
    B  entered values: B=0.3  fmt 0%
[67] A="Weight 2"
    B  entered values: B=0.4  fmt 0%
[68] A="Etc"
    B  entered values: B=0.2  fmt 0%
[69] A="Value 1"
    B  entered values: B=99999  fmt #,##0
[70] A="Value 2"
    B  entered values: B=999  fmt #,##0
[71] A="Etc"
    B  entered values: B=9  fmt #,##0
[72] A="Weighted average"
    B  =AVERAGE.WEIGHTED(B69:B71,B66:B68)   <- Google-only formula recovered from the export wrapper, as in B72; the stored result is all the export keeps  fmt #,##0
        values: B=33779
[73] A="Weighted geometric average (alternative version)" [note]
    B  =10^(( B66*LOG10(B69) + B67*LOG(B70) + B68*LOG(B71)) / SUM(B66,B67,B68))   <- as written in B73  fmt #,##0
        values: B=1628.76837
[75] A="Costs/Disbenefits to beneficiaries"
[76]
    A  ="Health disbenefits per "&$B$5&" per year"   <- as written in A76  (pattern 1 of 3 in this row)
        values: A=Health disbenefits per [person] per year
    C  ="DALY/"&$B$5&"/year"""   <- as written in C76  (pattern 2 of 3 in this row)
        values: C=DALY/[person]/year"
    L  =(I76+J76)/2   <- as written in L76  (pattern 3 of 3 in this row)
        values: L=0
    B,D:K  EMPTY (no value, no formula)
[78] A="Total impact per year"
[79] A="Total net [health/consumption] impact per year - New Zealand" | C="DALYs"
    B  =B39   <- as written in B79  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=51822.41646
    K  =K59+K62-K76   <- as written in K79  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=2763125.378
    L  =(I79+J79)/2   <- as written in L79  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[82] A="Reach of intervention"
[84]
    A  ="Number of "&$B$5&"s can reach a year when at scale"   <- as written in A84
        values: A=Number of [person]s can reach a year whe…
[85] A="[Subheading]"
[86] A="[informed input]" | C="count"
    J  =IF(I86="","", B86+(B86-I86))   <- as written in J86  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J86-$I86)=0,B86, NORMINV(rand(), AVERAGE($B86,(I86+J86)/2), (($J86-$I86)/(1.96*2))))   <- as written in K86  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=
    L  =(I86+J86)/2   <- as written in L86  (pattern 3 of 3 in this row)
        values: L=0
[87] A="[guess input]" | C="% reduction"
    J  =IF(I87="","", B87+(B87-I87))   <- as written in J87  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J87-$I87)=0,B87, NORMINV(rand(), AVERAGE($B87,(I87+J87)/2), (($J87-$I87)/(1.96*2))))   <- as written in K87  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I87+J87)/2   <- as written in L87  (pattern 3 of 3 in this row)
        values: L=0
[88] A="[calculation]"
    B,K  =B86*B87   <- as written in B88  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"""   <- as written in C88  (pattern 2 of 3 in this row)
        values: C=[person]s/year"
    L  =(I88+J88)/2   <- as written in L88  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[90]
    A  ="Total number of "&$B$5&"s can reach a year when at scale"   <- as written in A90
        values: A=Total number of [person]s can reach a ye…
[91]
    A  ="Number of "&$B$5&"s reached per year, at scale"   <- as written in A91  (pattern 1 of 4 in this row)
        values: A=Number of [person]s reached per year, at…
    B,K  =B88   <- as written in B91  (pattern 2 of 4 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"""   <- as written in C91  (pattern 3 of 4 in this row)
        values: C=[person]s/year"
    L  =(I91+J91)/2   <- as written in L91  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[94] A="Interim Result 1 – Cost effectiveness, assumes success, ignoring counterfactuals"
[95] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$26+B$27*B96   <- as written in B95  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=730083.6476, K=319977.8606
    L  =(I95+J95)/2   <- as written in L95  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[96] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B,K  =B91   <- as written in B96  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"   <- as written in C96  (pattern 2 of 3 in this row)
        values: C=[person]s/year
    L  =(I96+J96)/2   <- as written in L96  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[97] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B  =B$79   <- as written in B97  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=51822.41646
    C  =$B$6&"/year"   <- as written in C97  (pattern 2 of 4 in this row)
        values: C=[DALY]/year
    K  =K$79*K96   <- as written in K97  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=0
    L  =(I97+J97)/2   <- as written in L97  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[98] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B97/(B95/1000)   <- as written in B98  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=70.98147812, K=0
    C  =$B$6&"/$1000"   <- as written in C98  (pattern 2 of 3 in this row)
        values: C=[DALY]/$1000
    L  =(I98+J98)/2   <- as written in L98  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[99] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B95/B97   <- as written in B99  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=14.08818225
    C  ="$/"&$B$6   <- as written in C99  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[103] A="Tractability & counterfactuals"
[104] A="Probability of success etc"
[105] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%" | D="In our old analysis we estimated that the probability of success for a well-run policy advocacy campaign in this space was 20-30%. We use the lower end here given CEAP's shut down. [downward adjustment in 2026]" | E="Hilton, 2022"
    B  entered values: B=0.15  fmt 0%
[106] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=2
[107] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0  fmt 0%
[108] A="Counterfactuals due to change happening anyway"
[109] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="Best guess"
    B  entered values: B=0.02  fmt 0%
[110] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B109)),"never")   <- as written in B110  fmt 0.0
        values: B=34.30961849
[111] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B106&"yrs"   <- as written in A111  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B109)^B106   <- as written in B111  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.0396
[112] C="%"
    A  =" In case useful: Total prob. change happens within "&B106&"yrs"   <- as written in A112  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B105)*(1-B109)^B106   <- as written in B112  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.18366
[113]
    A  ="Counterfactuals due to treating "&B5&"s who would get treatment anyway"   <- as written in A113
        values: A=Counterfactuals due to treating [person]…
[114] A="Percent reached who would receive treatment if no new charity" | D="← something like this should be in the CEA. Not sure where. This line has not been integrated into calculations yet."
    B  entered values: B=0  fmt 0.0%
[115] A="Counterfactuals of what they money would have funded otherwise - New Zealand"
[116] A="We look at a random grant of similar size that was made by the New Zealand aid agency to determine the counterfactuals of this aid money. In this case we use a grant for tertiary education scholarships in Indonesia which has a grant size of 2,672,672 USD."
[117] A="Funded amount" | C="$" | D="Funding given to rural water supply access activities in Vanuatu" | E="https://d-portal.org/ctrack.html#view=act&aid=NZ-1-ACT-0001168"
    B  entered values: B=2672672  fmt #,##0.00
[118] A="Cost-effectiveness ($/DALY)" | C="$/DALY" | D="See BOTECs tab"
    B  =BOTECs!CM7   <- as written in B118  fmt #,##0.00
        values: B=2093.345203
[119] A="DALYs averted by grant" | C="DALYs"
    B  =B117/B118   <- as written in B119  fmt #,##0.00
        values: B=1276.746901
[120] A="Counterfactuals of what they money would have funded otherwise - Sweden"
[121] A="We look at a random grant of similar size that was made by the Swedish aid agency to determine the counterfactuals of this aid money. In this case we use a grant for UNICEF's teacher training program in Afghanistan which has a grant size of 1,886,241 USD."
[122] A="Funded amount" | C="$" | D="Funding given to Unicef's teacher training program in Afghanistan" | E="See Sweden education funding tab"
    B  ='Sweden Education Funding'!B10   <- as written in B122  fmt #,##0.00
        values: B=1886240.816
[123] A="Cost-effectiveness ($/DALY)" | C="$/DALY" | D="See BOTECs tab"
    B  =BOTECs!CM8   <- as written in B123  fmt #,##0.00
        values: B=117.7758332
[124] A="DALYs averted by grant" | C="DALYs"
    B  =B122/B123   <- as written in B124  fmt #,##0.00
        values: B=16015.51664
[125] A="Counterfactuals of what they money would have funded otherwise - Australia"
[126] A="We look at a random grant of similar size that was made by the Australian aid agency to determine the counterfactuals of this aid money. In this case we use a grant for vocational education training in Tonga which has a grant size of 3,572,226 USD."
[127] A="Funded amount" | C="$" | D="Funding given to Unicef's teacher training program in Afghanistan" | E="See Sweden education funding tab"
    B  ='Australia Education Funding'!B32   <- as written in B127  fmt #,##0.00
        values: B=3572226
[128] A="Cost-effectiveness ($/DALY)" | C="$/DALY" | D="See BOTECs tab"
    B  =BOTECs!CM9   <- as written in B128  fmt #,##0.00
        values: B=5611.955741
[129] A="DALYs averted by grant" | C="DALYs"
    B  =B127/B128   <- as written in B129  fmt #,##0.00
        values: B=636.5385196
[131] A="Interim Result 2 – cost effectiveness incl. probability of success and counterfactuals"
[132] A="New Zealand"
[133] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B134)   <- as written in B133  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=9.973664224
    C  =$B$6&"/$1000"   <- as written in C133  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[134] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =B26/(B39-B119)*1/(B$105*(1-B$111))   <- as written in B134  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=100.2640532
    C  ="$/"&$B$6   <- as written in C134  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[135] A="Sweden"
[136] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B137)   <- as written in B136  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=3.17762912
    C  =$B$6&"/$1000"   <- as written in C136  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[137] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =B95/(B42-B124)*1/(B$105*(1-B$111))   <- as written in B137  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=314.7000365
    C  ="$/"&$B$6   <- as written in C137  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[138] A="Australia"
[139] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B140)   <- as written in B139  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=12.3156365
    C  =$B$6&"/$1000"   <- as written in C139  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[140] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =B26/(B45-B129)*1/(B$105*(1-B$111))   <- as written in B140  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=81.19758973
    C  ="$/"&$B$6   <- as written in C140  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[142] A="Timing to scale and discounting"
[143] A="This section has not been completed as the cost-effectiveness estimate used for structured pedagogy already has discount rates applied and a timeline mapping of costs and impacts: Lesson plans CEA"
[145] A="Timing for fixed costs"
[146] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
[147] A="Period [1] – scaling costs"
[148] A="Cost period begins in year __ [fixed]" | C="Year"
[149] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
[150] A="Costs at period start" | C="$" | E="-"
    B  =B$12   <- as written in B150  fmt [$$]#,##0
        values: B=145000
[151] A="Costs at period end" | C="$"
    B  =B$13   <- as written in B151  fmt [$$]#,##0
        values: B=280000
[152] A="Step1: Increase per year" | C="$"
    B  =(B151-B150)/(B149-B148)   <- as written in B152  fmt [$$]#,##0
        values: B=#DIV/0!
[153] A="Step2: Total length of period" | C="years"
    B  =B149-B148+1   <- as written in B153  fmt #,##0.00
        values: B=1
[154] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$146)^B153   <- as written in B154  fmt 0.00%
        values: B=1
[155] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B150*((1-B154)) + B152*((1-B154)/(B$146)-1-(B153-1)*B154)) /(B$146))   <- as written in B155  fmt [$$]#,##0
        values: B=#DIV/0!
[156] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B155*(1-B$146)^(B148-1)   <- as written in B156  fmt [$$]#,##0
        values: B=#DIV/0!
[157] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B150*((1-(1-B$146)^(B149-B148+1))) + ((B151-B150)/(B149-B148))*((1-(1-B$146)^(B149-B148+1))/(B$146)-1-((B149-B148+1)-1)*(1-B$146)^(B149-B148+1))) /(B$146)) *(1-B$146)^(B148-1)   <- as written in B157  fmt [$$]#,##0
        values: B=#DIV/0!
[158] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$106<B148,0, IF(B$106>B149,B157, ((B150*((1-(1-B$146)^(B$106-B148+1))) + B152*((1-(1-B$146)^(B$106-B148+1))/(B$146)-1-((B$106-B148+1)-1)*(1-B$146)^(B$106-B148+1))) /(B$146)) *(1-B$146)^(B148-1) ))   <- as written in B158  fmt [$$]#,##0
        values: B=#DIV/0!
[159] A="Period [2] – ongoing costs"
[160] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
[161] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year"
[162] A="Costs each year over period are" | C="$/year"
    B  =B$13   <- as written in B162  fmt [$$]#,##0
        values: B=280000
[163] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B161="ongoing", B162/B$146, B162*((1-(1-B$146)^B161))/(B$146)) - B162*((1-(1-B$146)^(B160-1)))/(B$146))   <- as written in B163  fmt [$$]#,##0
        values: B=#DIV/0!
[164] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$106<B160,0,IF(B$106>=B161,B163, ( B162*((1-(1-B$146)^B$106))/(B$146) - B162*((1-(1-B$146)^(B160-1)))/(B$146) )))   <- as written in B164  fmt [$$]#,##0
        values: B=#DIV/0!
[166] A="Fixed costs: Other – one off costs"
    B  =IF(B$14=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B166  fmt #,##0
        values: B=
[167] A="Costs are spread out starting in year __" | C="Year"
[168] A="Costs are spread out ending in year __" | C="Year"
[169] A="Costs each year over period are"
    B  =B$14/(B168-B167+1)   <- as written in B169  fmt [$$]#,##0
        values: B=235187.5
[170] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B168="ongoing", B169/B$146, B169*((1-(1-B$146)^B168))/(B$146)) - B169*((1-(1-B$146)^(B167-1)))/(B$146))   <- as written in B170  fmt [$$]#,##0
        values: B=#DIV/0!
[171] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$106<B167,0,IF(B$106>=B168,B170, ( #REF!*((1-(1-B$146)^B$106))/(B$146) - #REF!*((1-(1-B$146)^(B167-1)))/(B$146) )))   <- as written in B171  fmt [$$]#,##0
        values: B=#DIV/0!
[173] A="Timing for impacts and variable costs"
[174] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%"
[175] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%"
[176] A="Effective discount rate, for reach of costs over time" [note]
    B  =B$146   <- as written in B176  fmt 0.0%
        values: B=
[177] A="Effective discount rate, for reach of impacts over time"
[178] A="Period [1] – initial scaling [scale increases each year]"
[179] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
[180] A="Number of people reached in first year of period 1 [suggest: 0]" [note] | C="People"
[181] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
[182] A="Cost in first year of period"
    B  =B180*$B$21   <- as written in B182  fmt [$$]#,##0
        values: B=0
[183] A="Impact in frist year of period"
    B  =B180*B$79   <- as written in B183  fmt #,##0
        values: B=0
[184]
    A  ="Additional "&$B$5&"s reached per year when at scale"   <- as written in A184  (pattern 1 of 3 in this row)
        values: A=Additional [person]s reached per year wh…
    B  =B$91   <- as written in B184  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=0
    C  =$B$5&"/year"   <- as written in C184  (pattern 3 of 3 in this row)
        values: C=[person]/year
[185]
    A  ="Additional "&$B$5&"s reached each year when scaling"   <- as written in A185  (pattern 1 of 3 in this row)
        values: A=Additional [person]s reached each year w…
    B  =(B184-B180)/(B181-B179)   <- as written in B185  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$5&"/year"   <- as written in C185  (pattern 3 of 3 in this row)
        values: C=[person]/year
[186] A="Additional cost each year when scaling" | C="$/year"
    B  =B$27*B185   <- as written in B186  fmt [$$]#,##0
        values: B=#DIV/0!
[187] A="Additional impact each year when scaling"
    B  =B$79*B185   <- as written in B187  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/year"   <- as written in C187  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[188] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B182*((1-(1-B$176)^(B181-B179+1))) + B186*((1-(1-B$176)^(B181-B179+1))/(B$176)-1-((B181-B179+1)-1)*(1-B$176)^(B181-B179+1))) /(B$176)) *(1-B$176)^(B179-1)   <- as written in B188  fmt [$$]#,##0
        values: B=#DIV/0!
[189] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B107* IF(B$106<B179,0, IF(B$106>B181,B188, ((B$27*B180*((1-(1-B$176)^(B$106-B179+1))) + B186*((1-(1-B$176)^(B$106-B179+1))/(B$176)-1-((B$106-B179+1)-1)*(1-B$176)^(B$106-B179+1))) /(B$176)) *(1-B$176)^(B179-1) ))   <- as written in B189  fmt [$$]#,##0
        values: B=#DIV/0!
[190] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B183*((1-(1-B$177)^(B181-B179+1))) + B187*((1-(1-B$177)^(B181-B179+1))/(B$177)-1-((B181-B179+1)-1)*(1-B$177)^(B181-B179+1))) /(B$177)) *(1-B$177)^(B179-1)   <- as written in B190  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C190  (pattern 2 of 2 in this row)
        values: C=[DALY]
[191] A="Period [2] – running at scale [scale is now constant each year]"
[192] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
[193] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  =B$161   <- as written in B193  fmt #,##0
        values: B=
[194] A="Annual number of people reached"
    B  =B$91   <- as written in B194  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$5&"/year"   <- as written in C194  (pattern 2 of 2 in this row)
        values: C=[person]/year
[195] A="Annual cost" | C="$/year"
    B  =B$27*B194   <- as written in B195  fmt [$$]#,##0
        values: B=0
[196] A="Annual Impact"
    B  =B$79*B194   <- as written in B196  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6&"/year"   <- as written in C196  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[197] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B193="ongoing", B195/B$176, B195*((1-(1-B$176)^B193))/(B$176)) - B195*((1-(1-B$176)^(B192-1)))/(B$176))   <- as written in B197  fmt [$$]#,##0
        values: B=#DIV/0!
[198] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$107* IF(B$106<B192,0,IF(B$106>=B193,B197, ( B195*((1-(1-B$176)^B$106))/(B$176) - B195*((1-(1-B$176)^(B192-1)))/(B$176) ) ))   <- as written in B198  fmt [$$]#,##0
        values: B=#DIV/0!
[199] A="NPV of impact over period [assumes steady]"
    B  =(IF(B193="ongoing", B196/B$177, B196*((1-(1-B$177)^B193))/(B$177)) - B196*((1-(1-B$177)^(B192-1)))/(B$177))   <- as written in B199  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C199  (pattern 2 of 2 in this row)
        values: C=[DALY]
[200] A="Total vairable costs"
[201] A="Total NPV of variable costs over period"
    B  =B$188+B$197   <- as written in B201  fmt [$$]#,##0
        values: B=#DIV/0!
[204] A="Total discounted costs accounting for chance of success"
[205] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$157+B$170+B$163+B$188+B$197   <- as written in B205  fmt [$$]#,##0
        values: B=#DIV/0!
[206] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$158+B$171+B$164+B$189+B$198   <- as written in B206  fmt [$$]#,##0
        values: B=#DIV/0!
[207] A="Total expected cost per successful charity" | C="$"
    B  =B205+((1-B$105)/B$105)*B206   <- as written in B207  fmt [$$]#,##0
        values: B=#DIV/0!
[209] A="Total discounted costs and impact over time"
[210] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B207   <- as written in B210  fmt #,##0
        values: B=#DIV/0!
[211] A="Total impact, NPV"
    B  =B$190+B$199   <- as written in B211  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C211  (pattern 2 of 2 in this row)
        values: C=[DALY]
[215] A="[OPTIONAL] Costs/savings to governments and other charities"
[216] A="↓ Hidden by default but reveal if you want to use ↓"
[217] A="1. KEY ASSUMPTIONS" [note]
[218] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[219] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[220] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[221] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[223] A="2. NON-CHARITY COSTS" [note]
[224] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[225] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[226] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$5&" per year"   <- as written in A226
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[228] A="3. NON-CHARITY COSTS TIMING"
[229] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[230] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B224*(1-B$146)^(B229-1)   <- as written in B230  fmt [$$]#,##0
        values: B=0
[231] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[232] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B193   <- as written in B232  fmt #,##0
        values: B=
[233] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B232="ongoing", B225/B$146, B225*((1-(1-B$146)^B232))/(B$146)) - B225*((1-(1-B$146)^(B231-1)))/(B$146))   <- as written in B233  fmt [$$]#,##0
        values: B=#DIV/0!
[234] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$5&" per year"   <- as written in A234
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[235] A="Total variable costs (discounted)" [note] | C="$"
    B  =B226/B$27*B$201*(1-B$176)^B234   <- as written in B235  fmt [$$]#,##0
        values: B=#DIV/0!
[236] A="Total non-charity costs"
    B  =B235+B233+B230   <- as written in B236  fmt [$$]#,##0
        values: B=#DIV/0!
[238] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[239] A="Would this money have been spent anyway?" | B="Yes/no"
[240]
    A:B  =A109   <- as written in A240  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0.02
[241]
    A:B  =A110   <- as written in A241
        values: A=In case useful: Number yrs until 50%+ ch…, B=34.30961849
[242] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[244] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B107/2   <- as written in B244  fmt 0%
        values: B=0
[245] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B244*B236   <- as written in B245  fmt [$$]#,##0
        values: B=#DIV/0!
[246] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B236+((1-B$105)/B$105)*B245   <- as written in B246  fmt [$$]#,##0
        values: B=#DIV/0!
[248] A="5. RESULTS"
[249] A="Average consumption in country/location" | C="$"
    B  =(B220*(10^9)*B221)/(B219*(10^6))   <- as written in B249  fmt [$$]#,##0
        values: B=#DIV/0!
[250] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B236*B218/(B219*(10^6))   <- as written in B250  fmt [$$]#,##0.00
        values: B=#DIV/0!
[251] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B250/B249))/ln(2)   <- as written in B251  fmt 0.00000
        values: B=#DIV/0!
[252] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B251*(B219*10^6)   <- as written in B252  fmt 0
        values: B=#DIV/0!
[253] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B252*B$32   <- as written in B253  fmt 0
        values: B=#DIV/0!
[254]
    A  =$B$6&" total cost/benefit"   <- as written in A254  (pattern 1 of 3 in this row)
        values: A=[DALY] total cost/benefit
    B  =IF(C254="[DALY]",B253,IF(C254="[Consumption doublings]",B252,"please fill"))   <- as written in B254  (pattern 2 of 3 in this row)  fmt 0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C254  (pattern 3 of 3 in this row)
        values: C=[DALY]
[255] A="↑ Hidden by default but reveal if you want to use ↑"
[258] A="Results"
[261] A="Timeline check"
[262] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[264] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$262=$B$148,$B$150,IF(C$262>$B$148,IF($B$149>=C$262,B264+$B$152,0),0))   <- as written in C264  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$262=$B$148,$B$150,IF(M$262>$B$148,IF($B$149>=M$262,H264+$B$152,0),0))   <- as written in M264  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$262=$B$148,$B$150,IF(AK$262>$B$148,IF($B$149>=AK$262,AI264+$B$152,0),0))   <- as written in AK264  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[265] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$262>=$B$160,IF(C$262<=$B$161,$B$162,0),0)   <- as written in C265  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[266] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$262>=$B$167,IF(C$262<=$B$168,$B$169,0),0)   <- as written in C266  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[267] A="Total fixed costs"
    B:H,M:AK  =SUM(B264:B266)   <- as written in B267  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[268] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$262=$B$179,$B$182,IF(C$262>$B$179,IF($B$181>=C$262,B268+$B$186,0),0))   <- as written in C268  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$262=$B$179,$B$182,IF(M$262>$B$179,IF($B$181>=M$262,H268+$B$186,0),0))   <- as written in M268  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$262=$B$179,$B$182,IF(AK$262>$B$179,IF($B$181>=AK$262,AI268+$B$186,0),0))   <- as written in AK268  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[269] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$262>=$B$192,IF(C$262<=$B$193,$B$195,0),0)   <- as written in C269  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[270] A="Total Variable costs"
    B:H,M:AK  =SUM(B268:B269)   <- as written in B270  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[271] A="Total costs"
    B:H,M:AK  =B267+B270   <- as written in B271  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[272] A="Total costs (if successful) discounted"
    B  =B267 + B270   <- as written in B272  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C267*(1-$B$146)^(C$262-1) + C270*(1-$B$176)^(C$262-1)   <- as written in C272  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK267/$B$146*(1-$B$146)^(AK$262-1) + AK270/$B$146*(1-$B$176)^(AK$262-1)   <- as written in AK272  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[273] A="NPV total costs, if charity successful"
    B  =SUM(B272:AK272)   <- as written in B273  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  =IF(ROUND(B273,0)=ROUND(B205,0),"$","ERROR please check formulas are corect")   <- as written in C273  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[275] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B262>$B$106,0,B267)   <- as written in B275  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[276] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$262>$B$106,0,$B$107*B270)   <- as written in B276  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[277] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B275:B276)   <- as written in B277  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[278] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B275*(1-$B$146)^(B$262-1) + B276*(1-$B$176)^(B$262-1)   <- as written in B278  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK275/$B$146*(1-$B$146)^(AK$262-1) + AK276/$B$176*(1-$B$176)^(AK$262-1)   <- as written in AK278  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[279] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B278:AG278)   <- as written in B279  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0
    C  =IF(ROUND(B279,0)=ROUND(B206,0),"$","ERROR please check formulas are corect")   <- as written in C279  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[281] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$262=$B$179,$B$183,IF(C$262>$B$179,IF($B$181>=C$262,B281+$B$187,0),0))   <- as written in C281  (pattern 1 of 2 in this row)
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$262=$B$179,$B$183,IF(M$262>$B$179,IF($B$181>=M$262,H281+$B$187,0),0))   <- as written in M281  (pattern 2 of 2 in this row)
        values: M=0
    I:L  EMPTY (no value, no formula)
[282] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$262>=$B$192,IF(C$262<=$B$193,$B$196,0),0)   <- as written in C282
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[283] A="Total impact"
    B:H,M:AK  =SUM(B281:B282)   <- as written in B283
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[284] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C283*(1-$B$177)^(C$262-1)   <- as written in C284  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK283/$B$177*(1-$B$177)^(AK$262-1)   <- as written in AK284  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[285] A="Total impact, NPV"
    B  =SUM(B284:AG284)   <- as written in B285  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =IF(ROUND(B285,0)=ROUND(B211,0),$B$6,"ERROR please check formulas are corect")   <- as written in C285  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[288] A="Result 3 – cost effectiveness, assume sucess"
[289] A="R3: Total cost, assume success" | C="$"
    B  =B$273   <- as written in B289  fmt [$$]#,##0
        values: B=#DIV/0!
[290] A="R3: Total reach of charity, assume success (not discounted)"
    B  =SUM(B$270:AG$270)/B$27   <- as written in B290  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$5&" reached"   <- as written in C290  (pattern 2 of 2 in this row)
        values: C=[person] reached
[291] A="R3: Total impact, assume success"
    B  =B$285   <- as written in B291  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C291  (pattern 2 of 2 in this row)
        values: C=[DALY]
[292] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =B291/(B289/1000)   <- as written in B292  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C292  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[293] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B289/B291   <- as written in B293  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C293  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[296] A="Cost effectiveness FINAL RESULT"
[297] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$273+((1-B$105)/B$105)*B$279   <- as written in B297  fmt [$$]#,##0
        values: B=#DIV/0!
[298] A="R4: Total impact"
    B  =B$285   <- as written in B298  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C298  (pattern 2 of 2 in this row)
        values: C=[DALY]
[299] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B298/(B297/1000)   <- as written in B299  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C299  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[300] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B297/B298   <- as written in B300  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C300  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[303] A="Result 5 – cost effectiveness, inc. costs to government and other actors"
[304] A="DISBENEFITS MODEL (Preferred)"
[305] A="R5: Total cost (per successful charity)" | C="$"
    B  =B297   <- as written in B305  fmt [$$]#,##0
        values: B=#DIV/0!
[306] A="R5: Total impact, inc benefits/disbenefits of gov costs etc"
    B  =B298+B$254   <- as written in B306  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C306  (pattern 2 of 2 in this row)
        values: C=[DALY]
[307] A="R5: Cost effectiveness per year (Impact/$1000)"
    B  =B306/(B305/1000)   <- as written in B307  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C307  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[308] A="R5: Cost effectiveness per year ($/Impact)"
    B  =B305/B306   <- as written in B308  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C308  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[310] A="NEGATIVE COSTS MODEL (Alternative)"
[311] A="R6: Total cost, inc gov costs (reduced)" | C="$"
    B  =B297+B218*B246   <- as written in B311  fmt [$$]#,##0
        values: B=#DIV/0!
[312] A="R6: Total impact"
    B  =B298   <- as written in B312  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C312  (pattern 2 of 2 in this row)
        values: C=[DALY]
[313] A="R6: Cost effectiveness per year (Impact/$1000)"
    B  =B312/(B311/1000)   <- as written in B313  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C313  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[314] A="R6: Cost effectiveness per year ($/Impact)"
    B  =B311/B312   <- as written in B314  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C314  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
```
