# CEA 3 - Cash

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
[2] A="Description of intervention"
[3] A="A policy organization lobbying for New Zealand to fund more global "best buys". In this specific example we would be lobbying them to fund an SMS vaccine intervention as we already have an in-house cost-effectiveness estimate of the impact of this and it is one of IPA's Best Bets. This lobbying effort will also include funding trips to visit organizations working on SMS vaccine reminders in Africa…" | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
[4] A="Geographic focus:" [note] | B="New Zealand" | D="We picked New Zealand despite Japan being top of the geographic assessment for the "best buys" ToC as there was more funding data available from NZ." | I="0. This is very optional." [note]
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
        values: K=93166.77094
    L  =(I12+J12)/2   <- as written in L12  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=145000
    E:H  EMPTY (no value, no formula)
[13] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$" | D="Default"
    B,I  entered values: B=280000, I=120000  fmt [$$]#,##0
    J  =IF(I13="","", B13+(B13-I13))   <- as written in J13  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=440000
    K  =IF(($J13-$I13)=0,B13, NORMINV(rand(), AVERAGE($B13,(I13+J13)/2), (($J13-$I13)/(1.96*2))))   <- as written in K13  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=180617.7132
    L  =(I13+J13)/2   <- as written in L13  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=280000
    E:H  EMPTY (no value, no formula)
[14] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | D="Policy costs: $50,000 + 5 x median local salary ($59,979)" | E="See NEW median salaries tab"
    B  =50000+(5*'NEW median salaries'!F189)   <- as written in B14  (pattern 1 of 4 in this row)  fmt [$$]#,##0
        values: B=349896.1476
    I  entered values: I=0  fmt [$$]#,##0
    J  =IF(I14="","", B14+(B14-I14))   <- as written in J14  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: J=699792.2952
    K  =IF(($J14-$I14)=0,B14, NORMINV(rand(), AVERAGE($B14,(I14+J14)/2), (($J14-$I14)/(1.96*2))))   <- as written in K14  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=405812.5405
    L  =(I14+J14)/2   <- as written in L14  (pattern 4 of 4 in this row)  fmt [$$]#,##0
        values: L=349896.1476
    C,F:H  EMPTY (no value, no formula)
[16] A="2. VARIABLE CHARITY COSTS"
[17]
    A  ="Cost of intervention per "&$B$5   <- as written in A17  (pattern 1 of 5 in this row)
        values: A=Cost of intervention per [person]
    C  ="$/"&$B$5   <- as written in C17  (pattern 2 of 5 in this row)
        values: C=$/[person]
    J  =IF(I17="","", B17+(B17-I17))   <- as written in J17  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J17-$I17)=0,B17, NORMINV(rand(), AVERAGE($B17,(I17+J17)/2), (($J17-$I17)/(1.96*2))))   <- as written in K17  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=
    L  =(I17+J17)/2   <- as written in L17  (pattern 5 of 5 in this row)  fmt [$$]#,##0
        values: L=0
    B,D:I  EMPTY (no value, no formula)
[18] A="Variable costs per [group] (for staff/training/set-up/etc)" | C="$"
    J  =IF(I18="","", B18+(B18-I18))   <- as written in J18  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J18-$I18)=0,B18, NORMINV(rand(), AVERAGE($B18,(I18+J18)/2), (($J18-$I18)/(1.96*2))))   <- as written in K18  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=
    L  =(I18+J18)/2   <- as written in L18  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
[19]
    A  ="Number of "&$B$5&" reached [by/in] in each [group/etc]"   <- as written in A19  (pattern 1 of 5 in this row)
        values: A=Number of [person] reached [by/in] in ea…
    C  ="$/"&$B$5   <- as written in C19  (pattern 2 of 5 in this row)
        values: C=$/[person]
    J  =IF(I19="","", B19+(B19-I19))   <- as written in J19  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J19-$I19)=0,B19, NORMINV(rand(), AVERAGE($B19,(I19+J19)/2), (($J19-$I19)/(1.96*2))))   <- as written in K19  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=
    L  =(I19+J19)/2   <- as written in L19  (pattern 5 of 5 in this row)  fmt [$$]#,##0
        values: L=0
    B,D:I  EMPTY (no value, no formula)
[20]
    A  ="Total cost per "&$B$5   <- as written in A20  (pattern 1 of 4 in this row)
        values: A=Total cost per [person]
    B,K  =B17+IF(B19="",0,B18/B19)   <- as written in B20  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: B=0, K=0
    C  ="$/"&$B$5   <- as written in C20  (pattern 3 of 4 in this row)
        values: C=$/[person]
    L  =(I20+J20)/2   <- as written in L20  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[24] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[25] A="Total fixed costs" | C="$"
    B  =B12+B14   <- as written in B25  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=494896.1476
    K  =K13   <- as written in K25  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=180617.7132
    L  =(I25+J25)/2   <- as written in L25  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[26] C="$"
    A  ="Total variable cost per "&$B$5   <- as written in A26  (pattern 1 of 3 in this row)
        values: A=Total variable cost per [person]
    B,K  =B20   <- as written in B26  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: B=0, K=0
    L  =(I26+J26)/2   <- as written in L26  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[29]
    A  ="Effects per "&$B$5   <- as written in A29
        values: A=Effects per [person]
[30] A="Key assumptions / data"
[31] A="One year of doubled consumption to DALYs [fixed]" | C="ratio"
    B  =1/2.3   <- as written in B31  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.4347826087
    I  entered values: I=0.1  fmt #,##0.000
    J  =IF(I31="","", B31+(B31-I31))   <- as written in J31  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: J=0.7695652174
    K  =IF(($J31-$I31)=0,B31, NORMINV(rand(), AVERAGE($B31,(I31+J31)/2), (($J31-$I31)/(1.96*2))))   <- as written in K31  (pattern 3 of 4 in this row)  fmt 0.000
        values: K=0.3801342472
    L  =(I31+J31)/2   <- as written in L31  (pattern 4 of 4 in this row)
        values: L=0.4347826087
    D:H  EMPTY (no value, no formula)
[32] A="Discount rate for impacts [1.5% for health, 4% for income/other]" | C="% discounted"
    B,I  entered values: B=0.04, I=0.01  fmt 0.0%
    J  =IF(I32="","", B32+(B32-I32))   <- as written in J32  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.07
    K  =IF(($J32-$I32)=0,B32, NORMINV(rand(), AVERAGE($B32,(I32+J32)/2), (($J32-$I32)/(1.96*2))))   <- as written in K32  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.05510812064
    L  =(I32+J32)/2   <- as written in L32  (pattern 3 of 3 in this row)
        values: L=0.04
    D:H  EMPTY (no value, no formula)
[34] A="Impact of new program funded"
[35] A="Average aid funding" | C="$" | D="Average grant size to health projects in NZ" | E="See NZ health funding tab"
    B  ='NZ Health Funding'!B353   <- as written in B35  (pattern 1 of 4 in this row)  fmt [$$]#,##0.00
        values: B=2234839.655
    J  =IF(I35="","", B35+(B35-I35))   <- as written in J35  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J35-$I35)=0,B35, NORMINV(rand(), AVERAGE($B35,(I35+J35)/2), (($J35-$I35)/(1.96*2))))   <- as written in K35  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=2234839.655
    L  =(I35+J35)/2   <- as written in L35  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[36] A="Cost-effectiveness of cash - $/DALY" | C="$/DALY" | D="We have said in the past that Give Directly's cost effectiveness is $836 per DALY-equivalent" | E="https://www.charityentrepreneurship.com/post/summary-of-our-charities-impact"
    B  entered values: B=836  fmt [$$]#,##0.00
[37] A="Total DALYs averted by cash transfers equal to average aid funding" | C="DALYs" | D="Total discounted DALYs averted from old SMS vaccine reminder CEA" | E="https://docs.google.com/spreadsheets/d/12ypIFzQcw9BCaNXnszpP0mf57DXF1ay7PETuB9QJDxA/edit?gid=924794990#gid=924794990"
    B  =B35/B36   <- as written in B37  fmt #,##0
        values: B=2673.253176
[38] A="Cost-effectiveness of cash - DALYs/$100" | C="DALYs/$1000"
    B  =B37/(B35/1000)   <- as written in B38  fmt #,##0.00
        values: B=1.196172249
[39] A="Total DALYs from donated amount" | C="DALYs"
    B  =B38*(B35/1000)   <- as written in B39  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=2673.253176
    J  =IF(I39="","", B39+(B39-I39))   <- as written in J39  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J39-$I39)=0,B39, NORMINV(rand(), AVERAGE($B39,(I39+J39)/2), (($J39-$I39)/(1.96*2))))   <- as written in K39  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=2673.253176
    L  =(I39+J39)/2   <- as written in L39  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[40] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change"
    J  =IF(I40="","", B40+(B40-I40))   <- as written in J40  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J40-$I40)=0,B40, NORMINV(rand(), AVERAGE($B40,(I40+J40)/2), (($J40-$I40)/(1.96*2))))   <- as written in K40  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I40+J40)/2   <- as written in L40  (pattern 3 of 3 in this row)
        values: L=0
[41] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change"
    J  =IF(I41="","", B41+(B41-I41))   <- as written in J41  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J41-$I41)=0,B41, NORMINV(rand(), AVERAGE($B41,(I41+J41)/2), (($J41-$I41)/(1.96*2))))   <- as written in K41  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I41+J41)/2   <- as written in L41  (pattern 3 of 3 in this row)
        values: L=0
[42] A="[Discounted effect size]" | C="DALYs"
    B,K  =#REF!*(1+B40)*(1+B41)   <- as written in B42  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=#REF!, K=#REF!
    L  =(I42+J42)/2   <- as written in L42  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[43] A="[calculation]" | C="count/year"
    L  =(I43+J43)/2   <- as written in L43
        values: L=0
[44] A="[Subheading]"
[45] A="[informed input]" | C="count"
    J  =IF(I45="","", B45+(B45-I45))   <- as written in J45  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J45-$I45)=0,B45, NORMINV(rand(), AVERAGE($B45,(I45+J45)/2), (($J45-$I45)/(1.96*2))))   <- as written in K45  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=
    L  =(I45+J45)/2   <- as written in L45  (pattern 3 of 3 in this row)
        values: L=0
[46] A="[guess input]" | C="% reduction"
    J  =IF(I46="","", B46+(B46-I46))   <- as written in J46  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J46-$I46)=0,B46, NORMINV(rand(), AVERAGE($B46,(I46+J46)/2), (($J46-$I46)/(1.96*2))))   <- as written in K46  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I46+J46)/2   <- as written in L46  (pattern 3 of 3 in this row)
        values: L=0
[47] A="[calculation]" | C="count/year"
    L  =(I47+J47)/2   <- as written in L47
        values: L=0
[48] A="Interim result"
[49]
    A  ="Impact per "&$B$5&" per year"   <- as written in A49  (pattern 1 of 3 in this row)
        values: A=Impact per [person] per year
    K  =K35   <- as written in K49  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=2234839.655
    L  =(I49+J49)/2   <- as written in L49  (pattern 3 of 3 in this row)
        values: L=0
    B:J  EMPTY (no value, no formula)
[50] A="Timing of effect"
[51] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note]
    B  entered values: B=1
    J  =IF(I51="","", B51+(B51-I51))   <- as written in J51  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J51-$I51)=0,B51, NORMINV(rand(), AVERAGE($B51,(I51+J51)/2), (($J51-$I51)/(1.96*2))))   <- as written in K51  (pattern 2 of 3 in this row)
        values: K=1
    L  =(I51+J51)/2   <- as written in L51  (pattern 3 of 3 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[52] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  entered values: B=0
    J  =IF(I52="","", B52+(B52-I52))   <- as written in J52  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J52-$I52)=0,B52, NORMINV(rand(), AVERAGE($B52,(I52+J52)/2), (($J52-$I52)/(1.96*2))))   <- as written in K52  (pattern 2 of 3 in this row)
        values: K=0
    L  =(I52+J52)/2   <- as written in L52  (pattern 3 of 3 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[53]
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A53  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    B,K  =IF(B51="ongoing", B49/B$32, B49*((1-(1-B$32)^B51))/(B$32)) *(1-B$32)^(B52)   <- as written in B53  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=0, K=2234839.655
    L  =(I53+J53)/2   <- as written in L53  (pattern 3 of 3 in this row)
        values: L=0
    C:J  EMPTY (no value, no formula)
[55] A="[Effect 2]"
[56]
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A56  (pattern 1 of 2 in this row)
        values: A=Value of impact in year of intervention …
    L  =(I56+J56)/2   <- as written in L56  (pattern 2 of 2 in this row)
        values: L=0
[58] A="↓ Some useful formulas for combining estimates: hide or delet this section below if not using it ↓"
[59] A="Combining estimates"
[60] A="Weight 1"
    B  entered values: B=0.3  fmt 0%
[61] A="Weight 2"
    B  entered values: B=0.4  fmt 0%
[62] A="Etc"
    B  entered values: B=0.2  fmt 0%
[63] A="Value 1"
    B  entered values: B=99999  fmt #,##0
[64] A="Value 2"
    B  entered values: B=999  fmt #,##0
[65] A="Etc"
    B  entered values: B=9  fmt #,##0
[66] A="Weighted average"
    B  =AVERAGE.WEIGHTED(B63:B65,B60:B62)   <- Google-only formula recovered from the export wrapper, as in B66; the stored result is all the export keeps  fmt #,##0
        values: B=33779
[67] A="Weighted geometric average (alternative version)" [note]
    B  =10^(( B60*LOG10(B63) + B61*LOG(B64) + B62*LOG(B65)) / SUM(B60,B61,B62))   <- as written in B67  fmt #,##0
        values: B=1628.76837
[69] A="Costs/Disbenefits to beneficiaries"
[70]
    A  ="Health disbenefits per "&$B$5&" per year"   <- as written in A70  (pattern 1 of 3 in this row)
        values: A=Health disbenefits per [person] per year
    C  ="DALY/"&$B$5&"/year"""   <- as written in C70  (pattern 2 of 3 in this row)
        values: C=DALY/[person]/year"
    L  =(I70+J70)/2   <- as written in L70  (pattern 3 of 3 in this row)
        values: L=0
    B,D:K  EMPTY (no value, no formula)
[72] A="Total impact per year"
[73] A="Total net [health/consumption] impact per year" | C="DALYs"
    B  =B39   <- as written in B73  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2673.253176
    K  =K53+K56-K70   <- as written in K73  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=2234839.655
    L  =(I73+J73)/2   <- as written in L73  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[76] A="Reach of intervention"
[78]
    A  ="Number of "&$B$5&"s can reach a year when at scale"   <- as written in A78
        values: A=Number of [person]s can reach a year whe…
[79] A="[Subheading]"
[80] A="[informed input]" | C="count"
    J  =IF(I80="","", B80+(B80-I80))   <- as written in J80  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J80-$I80)=0,B80, NORMINV(rand(), AVERAGE($B80,(I80+J80)/2), (($J80-$I80)/(1.96*2))))   <- as written in K80  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=
    L  =(I80+J80)/2   <- as written in L80  (pattern 3 of 3 in this row)
        values: L=0
[81] A="[guess input]" | C="% reduction"
    J  =IF(I81="","", B81+(B81-I81))   <- as written in J81  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J81-$I81)=0,B81, NORMINV(rand(), AVERAGE($B81,(I81+J81)/2), (($J81-$I81)/(1.96*2))))   <- as written in K81  (pattern 2 of 3 in this row)  fmt 0%
        values: K=
    L  =(I81+J81)/2   <- as written in L81  (pattern 3 of 3 in this row)
        values: L=0
[82] A="[calculation]"
    B,K  =B80*B81   <- as written in B82  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"""   <- as written in C82  (pattern 2 of 3 in this row)
        values: C=[person]s/year"
    L  =(I82+J82)/2   <- as written in L82  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[84]
    A  ="Total number of "&$B$5&"s can reach a year when at scale"   <- as written in A84
        values: A=Total number of [person]s can reach a ye…
[85]
    A  ="Number of "&$B$5&"s reached per year, at scale"   <- as written in A85  (pattern 1 of 4 in this row)
        values: A=Number of [person]s reached per year, at…
    B,K  =B82   <- as written in B85  (pattern 2 of 4 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"""   <- as written in C85  (pattern 3 of 4 in this row)
        values: C=[person]s/year"
    L  =(I85+J85)/2   <- as written in L85  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[86] A="Interim Result 1 – Cost effectiveness, assumes success, ignoring counterfactuals"
[87] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$25+B$26*B88   <- as written in B87  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=494896.1476, K=180617.7132
    L  =(I87+J87)/2   <- as written in L87  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[88] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B,K  =B85   <- as written in B88  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0, K=0
    C  =$B$5&"s/year"   <- as written in C88  (pattern 2 of 3 in this row)
        values: C=[person]s/year
    L  =(I88+J88)/2   <- as written in L88  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[89] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B  =B$73   <- as written in B89  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=2673.253176
    C  =$B$6&"/year"   <- as written in C89  (pattern 2 of 4 in this row)
        values: C=[DALY]/year
    K  =K$73*K88   <- as written in K89  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=0
    L  =(I89+J89)/2   <- as written in L89  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[90] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B89/(B87/1000)   <- as written in B90  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5.401644747, K=0
    C  =$B$6&"/$1000"   <- as written in C90  (pattern 2 of 3 in this row)
        values: C=[DALY]/$1000
    L  =(I90+J90)/2   <- as written in L90  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[91] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B87/B89   <- as written in B91  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=185.1287981
    C  ="$/"&$B$6   <- as written in C91  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[93] A="Tractability & counterfactuals"
[94] A="Probability of success etc"
[95] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%" | D="In our old analysis we estimated that the probability of success for a well-run policy advocacy campaign in this space was 20-30%. We use the lower end here given CEAP's shut down." | E="Hilton, 2022"
    B  entered values: B=0.2  fmt 0%
[96] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=2
[97] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0  fmt 0%
[98] A="Counterfactuals due to change happening anyway"
[99] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="Best guess"
    B  entered values: B=0.02  fmt 0%
[100] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B99)),"never")   <- as written in B100  fmt 0.0
        values: B=34.30961849
[101] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B96&"yrs"   <- as written in A101  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B99)^B96   <- as written in B101  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.0396
[102] C="%"
    A  =" In case useful: Total prob. change happens within "&B96&"yrs"   <- as written in A102  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B95)*(1-B99)^B96   <- as written in B102  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0.23168
[103] A="Counterfactuals of what they money would have funded otherwise"
[104] A="We look at a random grant of similar size that was made by the New Zealand aid agency to determine the counterfactuals of this aid money. In this case we use a grant to improve rural water supply access in Vanuatu (also see here for stated objectives) as the comparison grant as this is around a similar size to the grants being evaluated here (2,119,264 USD)"
[105] A="Funded amount" | C="$" | D="Funding given to rural water supply access activities in Vanuatu" | E="https://d-portal.org/ctrack.html#view=act&aid=NZ-1-ACT-0001168"
    B  entered values: B=2119264  fmt #,##0
[106] A="Cost-effectiveness ($/DALY)" | C="$/DALY" | D="In 2000 (the earliest year they had data for), 79.7% of the rural population in Vanuatu had access to drinking water. This means that there was already existing infrastructure for clean water access at the time this grant was initiated. GiveWell found that "water supply programs can cost $159 per disability-adjusted life-year (DALY) averted when implemented in areas without existing access to wate…" | E="https://washdata.org/data/household#!/table?geo0=country&geo1=VUT https://www.givewell.org/international/technical/programs/water-infrastructure"
    B  entered values: B=1974  fmt #,##0
[107] A="DALYs averted by grant" | C="DALYs"
    B  =B105/B106   <- as written in B107  fmt #,##0
        values: B=1073.588652
[108]
    A  ="Counterfactuals due to treating "&B5&"s who would get treatment anyway"   <- as written in A108
        values: A=Counterfactuals due to treating [person]…
[109] A="Percent reached who would receive treatment if no new charity" | D="← something like this should be in the CEA. Not sure where. This line has not been integrated into calculations yet."
    B  entered values: B=0  fmt 0.0%
[111] A="Interim Result 2 – cost effectiveness incl. probability of success and counterfactuals"
[112] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B113)   <- as written in B112  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.6208647273
    C  =$B$6&"/$1000"   <- as written in C112  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[113] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =(B87/(B89-B107)*1/(B$95*(1-B$101)))   <- as written in B113  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=1610.656808
    C  ="$/"&$B$6   <- as written in C113  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[117] A="Timing to scale and discounting"
[118] A="This section has not been completed as the cost-effectiveness estimate used for structured pedagogy already has discount rates applied and a timeline mapping of costs and impacts: Lesson plans CEA"
[120] A="Timing for fixed costs"
[121] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
[122] A="Period [1] – scaling costs"
[123] A="Cost period begins in year __ [fixed]" | C="Year"
[124] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
[125] A="Costs at period start" | C="$" | E="-"
    B  =B$12   <- as written in B125  fmt [$$]#,##0
        values: B=145000
[126] A="Costs at period end" | C="$"
    B  =B$13   <- as written in B126  fmt [$$]#,##0
        values: B=280000
[127] A="Step1: Increase per year" | C="$"
    B  =(B126-B125)/(B124-B123)   <- as written in B127  fmt [$$]#,##0
        values: B=#DIV/0!
[128] A="Step2: Total length of period" | C="years"
    B  =B124-B123+1   <- as written in B128  fmt #,##0.00
        values: B=1
[129] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$121)^B128   <- as written in B129  fmt 0.00%
        values: B=1
[130] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B125*((1-B129)) + B127*((1-B129)/(B$121)-1-(B128-1)*B129)) /(B$121))   <- as written in B130  fmt [$$]#,##0
        values: B=#DIV/0!
[131] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B130*(1-B$121)^(B123-1)   <- as written in B131  fmt [$$]#,##0
        values: B=#DIV/0!
[132] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B125*((1-(1-B$121)^(B124-B123+1))) + ((B126-B125)/(B124-B123))*((1-(1-B$121)^(B124-B123+1))/(B$121)-1-((B124-B123+1)-1)*(1-B$121)^(B124-B123+1))) /(B$121)) *(1-B$121)^(B123-1)   <- as written in B132  fmt [$$]#,##0
        values: B=#DIV/0!
[133] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$96<B123,0, IF(B$96>B124,B132, ((B125*((1-(1-B$121)^(B$96-B123+1))) + B127*((1-(1-B$121)^(B$96-B123+1))/(B$121)-1-((B$96-B123+1)-1)*(1-B$121)^(B$96-B123+1))) /(B$121)) *(1-B$121)^(B123-1) ))   <- as written in B133  fmt [$$]#,##0
        values: B=#DIV/0!
[134] A="Period [2] – ongoing costs"
[135] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
[136] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year"
[137] A="Costs each year over period are" | C="$/year"
    B  =B$13   <- as written in B137  fmt [$$]#,##0
        values: B=280000
[138] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B136="ongoing", B137/B$121, B137*((1-(1-B$121)^B136))/(B$121)) - B137*((1-(1-B$121)^(B135-1)))/(B$121))   <- as written in B138  fmt [$$]#,##0
        values: B=#DIV/0!
[139] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$96<B135,0,IF(B$96>=B136,B138, ( B137*((1-(1-B$121)^B$96))/(B$121) - B137*((1-(1-B$121)^(B135-1)))/(B$121) )))   <- as written in B139  fmt [$$]#,##0
        values: B=#DIV/0!
[141] A="Fixed costs: Other – one off costs"
    B  =IF(B$14=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B141  fmt #,##0
        values: B=
[142] A="Costs are spread out starting in year __" | C="Year"
[143] A="Costs are spread out ending in year __" | C="Year"
[144] A="Costs each year over period are"
    B  =B$14/(B143-B142+1)   <- as written in B144  fmt [$$]#,##0
        values: B=349896.1476
[145] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B143="ongoing", B144/B$121, B144*((1-(1-B$121)^B143))/(B$121)) - B144*((1-(1-B$121)^(B142-1)))/(B$121))   <- as written in B145  fmt [$$]#,##0
        values: B=#DIV/0!
[146] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$96<B142,0,IF(B$96>=B143,B145, ( #REF!*((1-(1-B$121)^B$96))/(B$121) - #REF!*((1-(1-B$121)^(B142-1)))/(B$121) )))   <- as written in B146  fmt [$$]#,##0
        values: B=#DIV/0!
[148] A="Timing for impacts and variable costs"
[149] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%"
[150] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%"
[151] A="Effective discount rate, for reach of costs over time" [note]
    B  =B$121   <- as written in B151  fmt 0.0%
        values: B=
[152] A="Effective discount rate, for reach of impacts over time"
[153] A="Period [1] – initial scaling [scale increases each year]"
[154] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
[155] A="Number of people reached in first year of period 1 [suggest: 0]" [note] | C="People"
[156] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
[157] A="Cost in first year of period"
    B  =B155*$B$20   <- as written in B157  fmt [$$]#,##0
        values: B=0
[158] A="Impact in frist year of period"
    B  =B155*B$73   <- as written in B158  fmt #,##0
        values: B=0
[159]
    A  ="Additional "&$B$5&"s reached per year when at scale"   <- as written in A159  (pattern 1 of 3 in this row)
        values: A=Additional [person]s reached per year wh…
    B  =B$85   <- as written in B159  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=0
    C  =$B$5&"/year"   <- as written in C159  (pattern 3 of 3 in this row)
        values: C=[person]/year
[160]
    A  ="Additional "&$B$5&"s reached each year when scaling"   <- as written in A160  (pattern 1 of 3 in this row)
        values: A=Additional [person]s reached each year w…
    B  =(B159-B155)/(B156-B154)   <- as written in B160  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$5&"/year"   <- as written in C160  (pattern 3 of 3 in this row)
        values: C=[person]/year
[161] A="Additional cost each year when scaling" | C="$/year"
    B  =B$26*B160   <- as written in B161  fmt [$$]#,##0
        values: B=#DIV/0!
[162] A="Additional impact each year when scaling"
    B  =B$73*B160   <- as written in B162  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/year"   <- as written in C162  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[163] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B157*((1-(1-B$151)^(B156-B154+1))) + B161*((1-(1-B$151)^(B156-B154+1))/(B$151)-1-((B156-B154+1)-1)*(1-B$151)^(B156-B154+1))) /(B$151)) *(1-B$151)^(B154-1)   <- as written in B163  fmt [$$]#,##0
        values: B=#DIV/0!
[164] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B97* IF(B$96<B154,0, IF(B$96>B156,B163, ((B$26*B155*((1-(1-B$151)^(B$96-B154+1))) + B161*((1-(1-B$151)^(B$96-B154+1))/(B$151)-1-((B$96-B154+1)-1)*(1-B$151)^(B$96-B154+1))) /(B$151)) *(1-B$151)^(B154-1) ))   <- as written in B164  fmt [$$]#,##0
        values: B=#DIV/0!
[165] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B158*((1-(1-B$152)^(B156-B154+1))) + B162*((1-(1-B$152)^(B156-B154+1))/(B$152)-1-((B156-B154+1)-1)*(1-B$152)^(B156-B154+1))) /(B$152)) *(1-B$152)^(B154-1)   <- as written in B165  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C165  (pattern 2 of 2 in this row)
        values: C=[DALY]
[166] A="Period [2] – running at scale [scale is now constant each year]"
[167] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
[168] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  =B$136   <- as written in B168  fmt #,##0
        values: B=
[169] A="Annual number of people reached"
    B  =B$85   <- as written in B169  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$5&"/year"   <- as written in C169  (pattern 2 of 2 in this row)
        values: C=[person]/year
[170] A="Annual cost" | C="$/year"
    B  =B$26*B169   <- as written in B170  fmt [$$]#,##0
        values: B=0
[171] A="Annual Impact"
    B  =B$73*B169   <- as written in B171  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6&"/year"   <- as written in C171  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[172] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B168="ongoing", B170/B$151, B170*((1-(1-B$151)^B168))/(B$151)) - B170*((1-(1-B$151)^(B167-1)))/(B$151))   <- as written in B172  fmt [$$]#,##0
        values: B=#DIV/0!
[173] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$97* IF(B$96<B167,0,IF(B$96>=B168,B172, ( B170*((1-(1-B$151)^B$96))/(B$151) - B170*((1-(1-B$151)^(B167-1)))/(B$151) ) ))   <- as written in B173  fmt [$$]#,##0
        values: B=#DIV/0!
[174] A="NPV of impact over period [assumes steady]"
    B  =(IF(B168="ongoing", B171/B$152, B171*((1-(1-B$152)^B168))/(B$152)) - B171*((1-(1-B$152)^(B167-1)))/(B$152))   <- as written in B174  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C174  (pattern 2 of 2 in this row)
        values: C=[DALY]
[175] A="Total vairable costs"
[176] A="Total NPV of variable costs over period"
    B  =B$163+B$172   <- as written in B176  fmt [$$]#,##0
        values: B=#DIV/0!
[179] A="Total discounted costs accounting for chance of success"
[180] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$132+B$145+B$138+B$163+B$172   <- as written in B180  fmt [$$]#,##0
        values: B=#DIV/0!
[181] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$133+B$146+B$139+B$164+B$173   <- as written in B181  fmt [$$]#,##0
        values: B=#DIV/0!
[182] A="Total expected cost per successful charity" | C="$"
    B  =B180+((1-B$95)/B$95)*B181   <- as written in B182  fmt [$$]#,##0
        values: B=#DIV/0!
[184] A="Total discounted costs and impact over time"
[185] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B182   <- as written in B185  fmt #,##0
        values: B=#DIV/0!
[186] A="Total impact, NPV"
    B  =B$165+B$174   <- as written in B186  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C186  (pattern 2 of 2 in this row)
        values: C=[DALY]
[190] A="[OPTIONAL] Costs/savings to governments and other charities"
[191] A="↓ Hidden by default but reveal if you want to use ↓"
[192] A="1. KEY ASSUMPTIONS" [note]
[193] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[194] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[195] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[196] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[198] A="2. NON-CHARITY COSTS" [note]
[199] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[200] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[201] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$5&" per year"   <- as written in A201
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[203] A="3. NON-CHARITY COSTS TIMING"
[204] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[205] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B199*(1-B$121)^(B204-1)   <- as written in B205  fmt [$$]#,##0
        values: B=0
[206] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[207] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B168   <- as written in B207  fmt #,##0
        values: B=
[208] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B207="ongoing", B200/B$121, B200*((1-(1-B$121)^B207))/(B$121)) - B200*((1-(1-B$121)^(B206-1)))/(B$121))   <- as written in B208  fmt [$$]#,##0
        values: B=#DIV/0!
[209] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$5&" per year"   <- as written in A209
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[210] A="Total variable costs (discounted)" [note] | C="$"
    B  =B201/B$26*B$176*(1-B$151)^B209   <- as written in B210  fmt [$$]#,##0
        values: B=#DIV/0!
[211] A="Total non-charity costs"
    B  =B210+B208+B205   <- as written in B211  fmt [$$]#,##0
        values: B=#DIV/0!
[213] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[214] A="Would this money have been spent anyway?" | B="Yes/no"
[215]
    A:B  =A99   <- as written in A215  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0.02
[216]
    A:B  =A100   <- as written in A216
        values: A=In case useful: Number yrs until 50%+ ch…, B=34.30961849
[217] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[219] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B97/2   <- as written in B219  fmt 0%
        values: B=0
[220] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B219*B211   <- as written in B220  fmt [$$]#,##0
        values: B=#DIV/0!
[221] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B211+((1-B$95)/B$95)*B220   <- as written in B221  fmt [$$]#,##0
        values: B=#DIV/0!
[223] A="5. RESULTS"
[224] A="Average consumption in country/location" | C="$"
    B  =(B195*(10^9)*B196)/(B194*(10^6))   <- as written in B224  fmt [$$]#,##0
        values: B=#DIV/0!
[225] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B211*B193/(B194*(10^6))   <- as written in B225  fmt [$$]#,##0.00
        values: B=#DIV/0!
[226] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B225/B224))/ln(2)   <- as written in B226  fmt 0.00000
        values: B=#DIV/0!
[227] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B226*(B194*10^6)   <- as written in B227  fmt 0
        values: B=#DIV/0!
[228] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B227*B$31   <- as written in B228  fmt 0
        values: B=#DIV/0!
[229]
    A  =$B$6&" total cost/benefit"   <- as written in A229  (pattern 1 of 3 in this row)
        values: A=[DALY] total cost/benefit
    B  =IF(C229="[DALY]",B228,IF(C229="[Consumption doublings]",B227,"please fill"))   <- as written in B229  (pattern 2 of 3 in this row)  fmt 0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C229  (pattern 3 of 3 in this row)
        values: C=[DALY]
[230] A="↑ Hidden by default but reveal if you want to use ↑"
[233] A="Results"
[236] A="Timeline check"
[237] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[239] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$237=$B$123,$B$125,IF(C$237>$B$123,IF($B$124>=C$237,B239+$B$127,0),0))   <- as written in C239  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$237=$B$123,$B$125,IF(M$237>$B$123,IF($B$124>=M$237,H239+$B$127,0),0))   <- as written in M239  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$237=$B$123,$B$125,IF(AK$237>$B$123,IF($B$124>=AK$237,AI239+$B$127,0),0))   <- as written in AK239  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[240] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$237>=$B$135,IF(C$237<=$B$136,$B$137,0),0)   <- as written in C240  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[241] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$237>=$B$142,IF(C$237<=$B$143,$B$144,0),0)   <- as written in C241  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[242] A="Total fixed costs"
    B:H,M:AK  =SUM(B239:B241)   <- as written in B242  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[243] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$237=$B$154,$B$157,IF(C$237>$B$154,IF($B$156>=C$237,B243+$B$161,0),0))   <- as written in C243  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$237=$B$154,$B$157,IF(M$237>$B$154,IF($B$156>=M$237,H243+$B$161,0),0))   <- as written in M243  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$237=$B$154,$B$157,IF(AK$237>$B$154,IF($B$156>=AK$237,AI243+$B$161,0),0))   <- as written in AK243  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[244] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$237>=$B$167,IF(C$237<=$B$168,$B$170,0),0)   <- as written in C244  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[245] A="Total Variable costs"
    B:H,M:AK  =SUM(B243:B244)   <- as written in B245  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[246] A="Total costs"
    B:H,M:AK  =B242+B245   <- as written in B246  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[247] A="Total costs (if successful) discounted"
    B  =B242 + B245   <- as written in B247  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C242*(1-$B$121)^(C$237-1) + C245*(1-$B$151)^(C$237-1)   <- as written in C247  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK242/$B$121*(1-$B$121)^(AK$237-1) + AK245/$B$121*(1-$B$151)^(AK$237-1)   <- as written in AK247  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[248] A="NPV total costs, if charity successful"
    B  =SUM(B247:AK247)   <- as written in B248  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  =IF(ROUND(B248,0)=ROUND(B180,0),"$","ERROR please check formulas are corect")   <- as written in C248  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[250] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B237>$B$96,0,B242)   <- as written in B250  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[251] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$237>$B$96,0,$B$97*B245)   <- as written in B251  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[252] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B250:B251)   <- as written in B252  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[253] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B250*(1-$B$121)^(B$237-1) + B251*(1-$B$151)^(B$237-1)   <- as written in B253  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK250/$B$121*(1-$B$121)^(AK$237-1) + AK251/$B$151*(1-$B$151)^(AK$237-1)   <- as written in AK253  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[254] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B253:AG253)   <- as written in B254  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0
    C  =IF(ROUND(B254,0)=ROUND(B181,0),"$","ERROR please check formulas are corect")   <- as written in C254  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[256] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$237=$B$154,$B$158,IF(C$237>$B$154,IF($B$156>=C$237,B256+$B$162,0),0))   <- as written in C256  (pattern 1 of 2 in this row)
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$237=$B$154,$B$158,IF(M$237>$B$154,IF($B$156>=M$237,H256+$B$162,0),0))   <- as written in M256  (pattern 2 of 2 in this row)
        values: M=0
    I:L  EMPTY (no value, no formula)
[257] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$237>=$B$167,IF(C$237<=$B$168,$B$171,0),0)   <- as written in C257
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[258] A="Total impact"
    B:H,M:AK  =SUM(B256:B257)   <- as written in B258
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[259] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C258*(1-$B$152)^(C$237-1)   <- as written in C259  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK258/$B$152*(1-$B$152)^(AK$237-1)   <- as written in AK259  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=#DIV/0!
    I:L  EMPTY (no value, no formula)
[260] A="Total impact, NPV"
    B  =SUM(B259:AG259)   <- as written in B260  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =IF(ROUND(B260,0)=ROUND(B186,0),$B$6,"ERROR please check formulas are corect")   <- as written in C260  (pattern 2 of 2 in this row)
        values: C=#DIV/0!
[263] A="Result 3 – cost effectiveness, assume sucess"
[264] A="R3: Total cost, assume success" | C="$"
    B  =B$248   <- as written in B264  fmt [$$]#,##0
        values: B=#DIV/0!
[265] A="R3: Total reach of charity, assume success (not discounted)"
    B  =SUM(B$245:AG$245)/B$26   <- as written in B265  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$5&" reached"   <- as written in C265  (pattern 2 of 2 in this row)
        values: C=[person] reached
[266] A="R3: Total impact, assume success"
    B  =B$260   <- as written in B266  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C266  (pattern 2 of 2 in this row)
        values: C=[DALY]
[267] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =B266/(B264/1000)   <- as written in B267  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C267  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[268] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B264/B266   <- as written in B268  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C268  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[271] A="Cost effectiveness FINAL RESULT"
[272] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$248+((1-B$95)/B$95)*B$254   <- as written in B272  fmt [$$]#,##0
        values: B=#DIV/0!
[273] A="R4: Total impact"
    B  =B$260   <- as written in B273  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C273  (pattern 2 of 2 in this row)
        values: C=[DALY]
[274] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B273/(B272/1000)   <- as written in B274  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C274  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[275] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B272/B273   <- as written in B275  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C275  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[278] A="Result 5 – cost effectiveness, inc. costs to government and other actors"
[279] A="DISBENEFITS MODEL (Preferred)"
[280] A="R5: Total cost (per successful charity)" | C="$"
    B  =B272   <- as written in B280  fmt [$$]#,##0
        values: B=#DIV/0!
[281] A="R5: Total impact, inc benefits/disbenefits of gov costs etc"
    B  =B273+B$229   <- as written in B281  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C281  (pattern 2 of 2 in this row)
        values: C=[DALY]
[282] A="R5: Cost effectiveness per year (Impact/$1000)"
    B  =B281/(B280/1000)   <- as written in B282  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C282  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[283] A="R5: Cost effectiveness per year ($/Impact)"
    B  =B280/B281   <- as written in B283  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C283  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[285] A="NEGATIVE COSTS MODEL (Alternative)"
[286] A="R6: Total cost, inc gov costs (reduced)" | C="$"
    B  =B272+B193*B221   <- as written in B286  fmt [$$]#,##0
        values: B=#DIV/0!
[287] A="R6: Total impact"
    B  =B273   <- as written in B287  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =$B$6   <- as written in C287  (pattern 2 of 2 in this row)
        values: C=[DALY]
[288] A="R6: Cost effectiveness per year (Impact/$1000)"
    B  =B287/(B286/1000)   <- as written in B288  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#DIV/0!
    C  =$B$6&"/$1000"   <- as written in C288  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[289] A="R6: Cost effectiveness per year ($/Impact)"
    B  =B286/B287   <- as written in B289  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=#DIV/0!
    C  ="$/"&$B$6   <- as written in C289  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
```
