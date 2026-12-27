# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
[2] A="Description of intervention"
[3] A="Teaching at the Right Level (TaRL) is an evidence-based education approach that groups children by learning level rather than age or grade to provide targeted instruction and improve foundational literacy and numeracy skills." | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
[4] A="Geographic focus:" [note] | B="Philippines" | I="0. This is very optional." [note]
[5] A="GDP per capita"
    B  =INDEX('Country data'!D:D,MATCH(B4,'Country data'!A:A,0))   <- as written in B5  fmt [$$]#,##0
        values: B=3499
[6] A="Beneficiary – this CEA models the costs effect and reach per:" [note] | B="person" | I="1. Add your best guess 90% confidence intervals." [note]
[7] A="Impact – this CEA models the impact in terms of:" | B="Consumption doubling" | I="2. Nice but not required if midpoint equals Column B." [note]
[8] I="3. Column K should match formulas in Column B." [note]
[9] I="4. Compare assumptions between spreadsheets." [note]
[10] A="Costs of intervention"
[12] A="1. FIXED COSTS"
[13] A="Operational costs"
[14] A="Fixed costs in first year [Suggest: $130,000]" | C="$" | D="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k"
    B,I  entered values: B=130000, I=60000  fmt [$$]#,##0
    J  =IF(I14="","", B14+(B14-I14))   <- as written in J14  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=200000
    K  =IF(($J14-$I14)=0,B14, NORMINV(rand(), AVERAGE($B14,(I14+J14)/2), (($J14-$I14)/(1.96*2))))   <- as written in K14  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=206843.0689
    L  =(I14+J14)/2   <- as written in L14  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=130000
    E:H  EMPTY (no value, no formula)
[15] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$"
    B,I  entered values: B=280000, I=120000  fmt [$$]#,##0
    J  =IF(I15="","", B15+(B15-I15))   <- as written in J15  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=440000
    K  =IF(($J15-$I15)=0,B15, NORMINV(rand(), AVERAGE($B15,(I15+J15)/2), (($J15-$I15)/(1.96*2))))   <- as written in K15  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=282232.6491
    L  =(I15+J15)/2   <- as written in L15  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=280000
    D:H  EMPTY (no value, no formula)
[16] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | C="$"
    B,I  entered values: B=0, I=0  fmt [$$]#,##0
    J  =IF(I16="","", B16+(B16-I16))   <- as written in J16  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=0
    K  =IF(($J16-$I16)=0,B16, NORMINV(rand(), AVERAGE($B16,(I16+J16)/2), (($J16-$I16)/(1.96*2))))   <- as written in K16  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=0
    L  =(I16+J16)/2   <- as written in L16  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
    D:H  EMPTY (no value, no formula)
[17] A="Core staff salaries"
[18] A="Estimate 1: 2 x median wage (AIM estimate)" | C="$" | D="Assuming 3 staff members, most likely a curriculum developer and two training coordinators" | E="Data: Salaries from Filip"
    B  =3*2*INDEX('Data Median salaries'!G:G,MATCH(B4,'Data Median salaries'!A:A,0))   <- as written in B18  fmt [$$]#,##0
        values: B=27899.23442
[19] A="Estimate 2: Median salary of teachers with 10+ years experience" | C="$" | D="Staff will likely be from this industry and/or expect salaries in line with this industry" | E="Glassdoor"
    B  =3*529*12   <- as written in B19  fmt [$$]#,##0
        values: B=19044
[20] A="Average estimate for a year" | C="$"
    B  =average(B18:B19)   <- as written in B20  fmt [$$]#,##0
        values: B=23471.61721
[21] A="Total fixed costs"
[22] A="First year" | C="$"
    B  =B20+B14   <- as written in B22  fmt [$$]#,##0
        values: B=153471.6172
[23] A="Ongoing" | C="$"
    B  =B20+B15   <- as written in B23  fmt [$$]#,##0
        values: B=303471.6172
[24] A="2. VARIABLE CHARITY COSTS"
[25] A="Cost of TaRL per learner"
[26] A="Estimate 1: Cost of TaRL a low-income country (2020)" | C="$/recipient" | D="Pratham stated cost per learner (linked paper references this original publication https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3956236 )" | E="https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DA3D0AAC19F94DC83B9211F963F8A4D7/S219458882300026Xa.pdf/div-class-title-improving-learning-in-low-and-lower-middle-income-countries-div.pdf"
    B  entered values: B=6.89  fmt [$$]#,##0.00
    J  =IF(I26="","", B26+(B26-I26))   <- as written in J26  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J26-$I26)=0,B26, NORMINV(rand(), AVERAGE($B26,(I26+J26)/2), (($J26-$I26)/(1.96*2))))   <- as written in K26  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=6.89
    L  =(I26+J26)/2   <- as written in L26  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
    F:I  EMPTY (no value, no formula)
[27] A="Estimate 2: Cost of TaRL in a lower-middle-income country (2020)" | C="$/recipient" | E="https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DA3D0AAC19F94DC83B9211F963F8A4D7/S219458882300026Xa.pdf/div-class-title-improving-learning-in-low-and-lower-middle-income-countries-div.pdf"
    B  entered values: B=23.43  fmt [$$]#,##0.00
[28] A="Average LIC GDP per capita" | C="$/capita"
    B  ='LIC, LMC'!F2   <- as written in B28  fmt [$$]#,##0
        values: B=683.7142857
[29] A="Average LMC GDP per capita" | C="$/capita"
    B  ='LIC, LMC'!F3   <- as written in B29  fmt [$$]#,##0
        values: B=2393.3
[30] A="Implied increase in cost per person, per $1 increase in GDP per capita"
    B  =(B27-B26)/(B29-B28)   <- as written in B30  fmt [$$]#,##0.00
        values: B=0.009674858571
[31] A="Cost in the chosen country" | C="$/person"
    B  =B26 + (B5-B28)*B30   <- as written in B31  fmt [$$]#,##0.00
        values: B=34.12749112
[32] A="USD inflation 2020-2024" | C="multiplier" | E="https://www.usinflationcalculator.com/"
    B  entered values: B=1.22  fmt #,##0.00
[33]
    A  ="Total cost per "&$B$6   <- as written in A33  (pattern 1 of 5 in this row)
        values: A=Total cost per person
    B  =B31*B32   <- as written in B33  (pattern 2 of 5 in this row)  fmt [$$]#,##0.00
        values: B=41.63553917
    C  ="$/"&$B$6   <- as written in C33  (pattern 3 of 5 in this row)
        values: C=$/person
    K  =K26+IF(#REF!="",0,#REF!/#REF!)   <- as written in K33  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=#REF!
    L  =(I33+J33)/2   <- as written in L33  (pattern 5 of 5 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[35] A="Note: costs to government (or other charities) are captured in the section below (not here)"
[37] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[38] A="Total fixed costs when at scale" | C="$"
    B,K  =B15   <- as written in B38  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=280000, K=282232.6491
    L  =(I38+J38)/2   <- as written in L38  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[39] C="$"
    A  ="Total variable cost per "&$B$6   <- as written in A39  (pattern 1 of 3 in this row)
        values: A=Total variable cost per person
    B,K  =B33   <- as written in B39  (pattern 2 of 3 in this row)  fmt [$$]#,##0.00
        values: B=41.63553917, K=#REF!
    L  =(I39+J39)/2   <- as written in L39  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[42]
    A  ="Effects per "&$B$6   <- as written in A42
        values: A=Effects per person
[43] A="Key assumptions / data"
[44] A="One year of doubled consumption to DALYs [fixed]" | C="ratio"
    B  =1/2.5   <- as written in B44  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.4
    I  entered values: I=0.1  fmt #,##0.000
    J  =IF(I44="","", B44+(B44-I44))   <- as written in J44  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: J=0.7
    K  =IF(($J44-$I44)=0,B44, NORMINV(rand(), AVERAGE($B44,(I44+J44)/2), (($J44-$I44)/(1.96*2))))   <- as written in K44  (pattern 3 of 4 in this row)  fmt 0.000
        values: K=0.5691590337
    L  =(I44+J44)/2   <- as written in L44  (pattern 4 of 4 in this row)
        values: L=0.4
    D:H  EMPTY (no value, no formula)
[45] A="Discount rate for impacts [1.4% for health, 4% for icome/other]" | C="% discounted" | D="DALY value assigned to doubling consumption for one person for one year" | E="https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B,I  entered values: B=0.04, I=0.01  fmt 0.0%
    J  =IF(I45="","", B45+(B45-I45))   <- as written in J45  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.07
    K  =IF(($J45-$I45)=0,B45, NORMINV(rand(), AVERAGE($B45,(I45+J45)/2), (($J45-$I45)/(1.96*2))))   <- as written in K45  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.03488989589
    L  =(I45+J45)/2   <- as written in L45  (pattern 3 of 3 in this row)
        values: L=0.04
    F:H  EMPTY (no value, no formula)
[47] A="Income effects"
[48] A="Lifetime earnings return to education quality"
[49] A="Income increase from 1 SD increase in test scores" | C="e.g. DALYs / count / % reduction / etc" | D="Using lower end estimate from most cited study on the income effects of improved test scores: 1 SD improvement in test scores leads to a 10-45% income increase. Consistent with approach used in the SP report." | E="https://docs.google.com/document/d/18v_i5NLxG5QSQIfNm3ADmcT5qEuJEeY6R4N0Eq9ilN4/edit?tab=t.0"
    B  entered values: B=0.1  fmt 0%
    J  =IF(I49="","", B49+(B49-I49))   <- as written in J49  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J49-$I49)=0,B49, NORMINV(rand(), AVERAGE($B49,(I49+J49)/2), (($J49-$I49)/(1.96*2))))   <- as written in K49  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=0.1
    L  =(I49+J49)/2   <- as written in L49  (pattern 3 of 3 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[50] A="Education effects of TaRL"
[51] A="Effect of TaRL on test scores (SD)" | C="SD" | D="This is roughly in line with Angrist and Meager (2023) who concluded that the meta-analytic average effect is "0.42 SD when taken up and 0.85 SD when implemented with high fidelity" - but these effects are then attenuated due to imperfect uptake and fidelity" [note] | E="https://edworkingpapers.com/sites/default/files/ai23-802.pdf"
    B  =B54*B52+B55*B53   <- as written in B51  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.365
    J  =IF(I51="","", B51+(B51-I51))   <- as written in J51  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J51-$I51)=0,B51, NORMINV(rand(), AVERAGE($B51,(I51+J51)/2), (($J51-$I51)/(1.96*2))))   <- as written in K51  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=0.365
    L  =(I51+J51)/2   <- as written in L51  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[52] A="% teacher-led programs" | D="It is unclear to us (Mix and Filip) which model we should assume the charity would deliver. Volunteer-led models are up to 3x more effective, but their feasibility may depend on the local context of the target country. We're using a 50/50 split. Future users should pick whichever value is most appropriate for their program/their target country."
    B  entered values: B=0.5  fmt 0%
[53] A="% volunteer-led programs"
    B  =1-B52   <- as written in B53  fmt 0%
        values: B=0.5
[54] A="Effect of teacher-led programs (SD)" | C="SD" | E="https://edworkingpapers.com/sites/default/files/ai23-802.pdf"
    B  entered values: B=0.24  fmt #,##0.00
[55] A="Effect of volunteer-led programs (SD)" | C="SD" | E="https://edworkingpapers.com/sites/default/files/ai23-802.pdf"
    B  entered values: B=0.49  fmt #,##0.00
[56] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change" | D="To account for imperfect uptake and/or fidelity" | E="https://edworkingpapers.com/sites/default/files/ai23-802.pdf"
    B  entered values: B=-0.3  fmt 0%
    J  =IF(I56="","", B56+(B56-I56))   <- as written in J56  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J56-$I56)=0,B56, NORMINV(rand(), AVERAGE($B56,(I56+J56)/2), (($J56-$I56)/(1.96*2))))   <- as written in K56  (pattern 2 of 3 in this row)  fmt 0%
        values: K=-0.3
    L  =(I56+J56)/2   <- as written in L56  (pattern 3 of 3 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[57] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change" | D="Small subjective discount, out of caution."
    B  entered values: B=-0.1  fmt 0%
    J  =IF(I57="","", B57+(B57-I57))   <- as written in J57  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J57-$I57)=0,B57, NORMINV(rand(), AVERAGE($B57,(I57+J57)/2), (($J57-$I57)/(1.96*2))))   <- as written in K57  (pattern 2 of 3 in this row)  fmt 0%
        values: K=-0.1
    L  =(I57+J57)/2   <- as written in L57  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[58] A="Discounted effect size" | C="SD"
    B,K  =B51*(1+B56)*(1+B57)   <- as written in B58  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.22995, K=0.22995
    L  =(I58+J58)/2   <- as written in L58  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[59]
    L  =(I59+J59)/2   <- as written in L59
        values: L=0
[60] A="Income effects"
[61] A="Increased income per SD improvement in learning" | C="%/SD"
    B  =B49   <- as written in B61  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    L  =(I61+J61)/2   <- as written in L61  (pattern 2 of 2 in this row)
        values: L=0
[62] A="Increased income per learner (for a child that starts in year 1)" | C="%"
    B  =B61*B58   <- as written in B62  fmt 0.00%
        values: B=0.022995
[63] A="Future fertility in the Philippines (rough projection)" | E="https://www.macrotrends.net/global-metrics/countries/PHL/philippines/fertility-rate" | F="Note that this should vary by country. Future users should update this (either for all countries, or by simply plugging in an input for a specific country of interest."
    B  entered values: B=1.9  fmt 0.00
[64] A="Multiplier for resource sharing" | F="Note: I've updated this based on the logic that we don't know whether we're benefiting the primary earner (typically the man) or the secondary one. The 1.5 denominator makes sense if we know we're benefiting the primary one; otherwise, this should be 2. I'm applying this on all of our CEAs where appropriate."
    B  =(2+B63)/2   <- as written in B64  fmt 0.00
        values: B=1.95
[65] A="Consumption doubling" | C="consumption doublings/person"
    B  =log(1+B62,2)*B64   <- as written in B65  fmt 0.000
        values: B=0.06395823285
[66] A="Interim result"
[67]
    A  ="Impact per "&$B$6&" per year"   <- as written in A67  (pattern 1 of 4 in this row)
        values: A=Impact per person per year
    B  =B65   <- as written in B67  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: B=0.06395823285
    K  =K49   <- as written in K67  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=0.1
    L  =(I67+J67)/2   <- as written in L67  (pattern 4 of 4 in this row)
        values: L=0
    C:J  EMPTY (no value, no formula)
[68] A="Timing of effect"
[69] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | C="years" | D="Assuming 45 years of a working career"
    B  entered values: B=45
    J  =IF(I69="","", B69+(B69-I69))   <- as written in J69  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J69-$I69)=0,B69, NORMINV(rand(), AVERAGE($B69,(I69+J69)/2), (($J69-$I69)/(1.96*2))))   <- as written in K69  (pattern 2 of 3 in this row)
        values: K=45
    L  =(I69+J69)/2   <- as written in L69  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[70] A="Delay on impact starting from intervention date [Suggest: 0]" | C="years" | D="Assuming intervention at age 9 and enter labour force around 18. Possibly younger. Need to look into for country specifics."
    B  entered values: B=9
    J  =IF(I70="","", B70+(B70-I70))   <- as written in J70  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J70-$I70)=0,B70, NORMINV(rand(), AVERAGE($B70,(I70+J70)/2), (($J70-$I70)/(1.96*2))))   <- as written in K70  (pattern 2 of 3 in this row)
        values: K=9
    L  =(I70+J70)/2   <- as written in L70  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[71]
    A  ="Value of impact in year of intervention (discounted), per "&$B$6   <- as written in A71  (pattern 1 of 4 in this row)
        values: A=Value of impact in year of intervention …
    B  =B67*((1-(1-B$45)^B69))/(B$45) *(1-B$45)^(B70)   <- as written in B71  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: B=0.9309375728
    K  =IF(K69="ongoing", K67/K$45, K67*((1-(1-K$45)^K69))/(K$45)) *(1-K$45)^(K70)   <- as written in K71  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=1.660890809
    L  =(I71+J71)/2   <- as written in L71  (pattern 4 of 4 in this row)
        values: L=0
    C:J  EMPTY (no value, no formula)
[74] A="Total impact per person per year"
[75] A="Total net [health/consumption] impact per person per year" | C="Consumption doublings/person/year"
    B  =B71   <- as written in B75  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.9309375728
    K  =K71+#REF!-#REF!   <- as written in K75  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I75+J75)/2   <- as written in L75  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[78] A="Reach of intervention"
[80]
    A  ="Number of "&$B$6&"s can reach a year when at scale"   <- as written in A80
        values: A=Number of persons can reach a year when …
[81] A="Population eligible for TaRL" | C="students"
    B  =INDEX('Country data'!F:F,MATCH(B4,'Country data'!A:A,0))   <- as written in B81  fmt #,##0
        values: B=17278421.61
[82] A="% schools reached when at scale" | D="Subjective"
    B  entered values: B=0.1  fmt 0%
    K  =#REF!*#REF!   <- as written in K82  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I82+J82)/2   <- as written in L82  (pattern 2 of 2 in this row)
        values: L=0
    C,E:J  EMPTY (no value, no formula)
[83] C="people/year"
    A  ="Number of "&$B$6&"s reached per year, at scale"   <- as written in A83  (pattern 1 of 4 in this row)
        values: A=Number of persons reached per year, at s…
    B  =B82*B81   <- as written in B83  (pattern 2 of 4 in this row)  fmt #,##0
        values: B=1727842.161
    K  =K82   <- as written in K83  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I83+J83)/2   <- as written in L83  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[86] A="Interim Result 1 – cost effectiveness, at scale, assume success, ignoring counterfactuals"
[87] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$38+B$39*B88   <- as written in B87  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=72219639.97, K=#REF!
    L  =(I87+J87)/2   <- as written in L87  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[88] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals" | C="people/year"
    B,K  =B83   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1727842.161, K=#REF!
    L  =(I88+J88)/2   <- as written in L88  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[89] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B,K  =B$75*B88   <- as written in B89  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1608513.188, K=#REF!
    C  =$B$7&"s/year"   <- as written in C89  (pattern 2 of 3 in this row)
        values: C=Consumption doublings/year
    L  =(I89+J89)/2   <- as written in L89  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[90] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B89/(B87/1000)   <- as written in B90  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=22.27251739, K=#REF!
    C  =$B$7&"s/$1000"   <- as written in C90  (pattern 2 of 3 in this row)
        values: C=Consumption doublings/$1000
    L  =(I90+J90)/2   <- as written in L90  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[91] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B87/B89   <- as written in B91  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=44.89838227
    C  ="$/"&$B$7   <- as written in C91  (pattern 2 of 2 in this row)
        values: C=$/Consumption doubling
[93] A="% of costs that are fixed"
    B  =B38/B87   <- as written in B93  fmt 0.0%
        values: B=0.003877061698
[96] A="Tractability & counterfactuals"
[97] A="Probability of success etc"
[98] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%"
    B  entered values: B=1  fmt 0%
[99] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=4
[100] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0.4  fmt 0%
[101] A="Counterfactuals due to change happening anyway"
[102] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="We've set this to 0, with the reasoning that TaRL is a complex intervention that has to be delivered by someone - it won't happen on its own. And if someone else would have counterfactually delivered it (e.g., another NGO), that shouldn't decrease the modeled cost-effectiveness; only neglectedness."
    B  entered values: B=0  fmt 0%
[103] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B102)),"never")   <- as written in B103  fmt 0.0
        values: B=never
[104] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B99&"yrs"   <- as written in A104  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B102)^B99   <- as written in B104  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0
[105] C="%"
    A  =" In case useful: Total prob. change happens within "&B99&"yrs"   <- as written in A105  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B98)*(1-B102)^B99   <- as written in B105  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=1
[107] A="Interim Result 2 – cost effectiveness, at scale"
[108] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B109)   <- as written in B108  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=22.27251739
    C  =$B$7&"s/$1000"   <- as written in C108  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/$1000
[109] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =B$91*1/(B$98*(1-B$104))   <- as written in B109  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=44.89838227
    C  ="$/"&$B$7   <- as written in C109  (pattern 2 of 2 in this row)
        values: C=$/Consumption doubling
[112] A="Timing to scale and discounting"
[113] A="This section provide a check on the timeline, below. The timeline is easier to read and understand and should give the same result. As such keep some of the calcualtions here hidden."
[115] A="Timing for fixed costs"
[116] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
    B  entered values: B=0.04  fmt 0.0%
[117] A="Period [1] – scaling costs"
[118] A="Cost period begins in year __ [fixed]" | C="Year"
    B  entered values: B=1  fmt #,##0
[119] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year" | D="In line with SP. Seems reasonable - scaling up TaRL is hard."
    B  entered values: B=8  fmt #,##0
[120] A="Costs at period start" | C="$" | E="-"
    B  =B$14   <- as written in B120  fmt [$$]#,##0
        values: B=130000
[121] A="Costs at period end" | C="$"
    B  =B$15   <- as written in B121  fmt [$$]#,##0
        values: B=280000
[122] A="Step1: Increase per year" | C="$"
    B  =(B121-B120)/(B119-B118)   <- as written in B122  fmt [$$]#,##0
        values: B=21428.57143
[123] A="Step2: Total length of period" | C="years"
    B  =B119-B118+1   <- as written in B123  fmt #,##0.00
        values: B=8
[124] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$116)^B123   <- as written in B124  fmt 0.00%
        values: B=0.721389579
[125] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B120*((1-B124)) + B122*((1-B124)/(B$116)-1-(B123-1)*B124)) /(B$116))   <- as written in B125  fmt [$$]#,##0
        values: B=1395948.229
[126] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B125*(1-B$116)^(B118-1)   <- as written in B126  fmt [$$]#,##0
        values: B=1395948.229
[127] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B120*((1-(1-B$116)^(B119-B118+1))) + ((B121-B120)/(B119-B118))*((1-(1-B$116)^(B119-B118+1))/(B$116)-1-((B119-B118+1)-1)*(1-B$116)^(B119-B118+1))) /(B$116)) *(1-B$116)^(B118-1)   <- as written in B127  fmt [$$]#,##0
        values: B=1395948.229
[128] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$99<B118,0, IF(B$99>B119,B127, ((B120*((1-(1-B$116)^(B$99-B118+1))) + B122*((1-(1-B$116)^(B$99-B118+1))/(B$116)-1-((B$99-B118+1)-1)*(1-B$116)^(B$99-B118+1))) /(B$116)) *(1-B$116)^(B118-1) ))   <- as written in B128  fmt [$$]#,##0
        values: B=606568.1371
[129] A="Period [2] – ongoing costs"
[130] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
    B  =B$119+1   <- as written in B130  fmt #,##0
        values: B=9
[131] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | B="ongoing" | C="Year"
[132] A="Costs each year over period are" | C="$/year"
    B  =B$15   <- as written in B132  fmt [$$]#,##0
        values: B=280000
[133] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B131="ongoing", B132/B$116, B132*((1-(1-B$116)^B131))/(B$116)) - B132*((1-(1-B$116)^(B130-1)))/(B$116))   <- as written in B133  fmt [$$]#,##0
        values: B=5049727.053
[134] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$99<B130,0,IF(B$99>=B131,B133, ( B132*((1-(1-B$116)^B$99))/(B$116) - B132*((1-(1-B$116)^(B130-1)))/(B$116) )))   <- as written in B134  fmt [$$]#,##0
        values: B=0
[136] A="Fixed costs: Other – one off costs"
    B  =IF(B$16=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B136  fmt #,##0
        values: B=← You have $0 one-off costs so can ignor…
[137] A="Costs are spread out starting in year __" | C="Year"
    B  entered values: B=2
[138] A="Costs are spread out ending in year __" | C="Year"
    B  entered values: B=2
[139] A="Costs each year over period are"
    B  =B$16/(B138-B137+1)   <- as written in B139  fmt [$$]#,##0
        values: B=0
[140] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B138="ongoing", B139/B$116, B139*((1-(1-B$116)^B138))/(B$116)) - B139*((1-(1-B$116)^(B137-1)))/(B$116))   <- as written in B140  fmt [$$]#,##0
        values: B=0
[141] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$99<B137,0,IF(B$99>=B138,B140, ( #REF!*((1-(1-B$116)^B$99))/(B$116) - #REF!*((1-(1-B$116)^(B137-1)))/(B$116) )))   <- as written in B141  fmt [$$]#,##0
        values: B=0
[143] A="Timing for impacts and variable costs"
[144] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%"
[145] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%"
[146] A="Effective discount rate, for reach of costs over time" [note]
    B  =B$116   <- as written in B146  fmt 0.0%
        values: B=0.04
[147] A="Effective discount rate, for reach of impacts over time"
    B  =B$45+B$102-(B144+B145)   <- as written in B147  fmt 0.0%
        values: B=0.04
[148] A="Period [1] – initial scaling [scale increases each year]"
[149] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
    B  entered values: B=0  fmt #,##0
[150] A="Number of people reached in first year of period 1 [suggest: 0]" [note] | C="People"
    B  entered values: B=0  fmt #,##0
[151] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
    B  =B119   <- as written in B151  fmt #,##0
        values: B=8
[152] A="Cost in first year of period"
    B  =B150*$B$33   <- as written in B152  fmt [$$]#,##0
        values: B=0
[153] A="Impact in first year of period"
    B  =B150*B$75   <- as written in B153  fmt #,##0
        values: B=0
[154]
    A  ="Additional "&$B$6&"s reached per year when at scale"   <- as written in A154  (pattern 1 of 3 in this row)
        values: A=Additional persons reached per year when…
    B  =B$83   <- as written in B154  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=1727842.161
    C  =$B$6&"/year"   <- as written in C154  (pattern 3 of 3 in this row)
        values: C=person/year
[155]
    A  ="Additional "&$B$6&"s reached each year when scaling"   <- as written in A155  (pattern 1 of 3 in this row)
        values: A=Additional persons reached each year whe…
    B  =(B154-B150)/(B151-B149)   <- as written in B155  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=215980.2701
    C  =$B$6&"/year"   <- as written in C155  (pattern 3 of 3 in this row)
        values: C=person/year
[156] A="Additional cost each year when scaling" | C="$/year"
    B  =B$39*B155   <- as written in B156  fmt [$$]#,##0
        values: B=8992454.997
[157] A="Additional impact each year when scaling"
    B  =B$75*B155   <- as written in B157  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=201064.1484
    C  =$B$7&"/year"   <- as written in C157  (pattern 2 of 2 in this row)
        values: C=Consumption doubling/year
[158] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B152*((1-(1-B$146)^(B151-B149+1))) + B156*((1-(1-B$146)^(B151-B149+1))/(B$146)-1-((B151-B149+1)-1)*(1-B$146)^(B151-B149+1))) /(B$146)) *(1-B$146)^(B149-1)   <- as written in B158  fmt [$$]#,##0
        values: B=268457130.6
[159] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B100* IF(B$99<B149,0, IF(B$99>B151,B158, ((B$39*B150*((1-(1-B$146)^(B$99-B149+1))) + B156*((1-(1-B$146)^(B$99-B149+1))/(B$146)-1-((B$99-B149+1)-1)*(1-B$146)^(B$99-B149+1))) /(B$146)) *(1-B$146)^(B149-1) ))   <- as written in B159  fmt [$$]#,##0
        values: B=33177641.13
[160] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B153*((1-(1-B$147)^(B151-B149+1))) + B157*((1-(1-B$147)^(B151-B149+1))/(B$147)-1-((B151-B149+1)-1)*(1-B$147)^(B151-B149+1))) /(B$147)) *(1-B$147)^(B149-1)   <- as written in B160  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6002488.127
    C  =$B$7   <- as written in C160  (pattern 2 of 2 in this row)
        values: C=Consumption doubling
[161] A="Period [2] – running at scale [scale is now constant each year]"
[162] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
    B  entered values: B=8  fmt #,##0
[163] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  =B$131   <- as written in B163  fmt #,##0
        values: B=ongoing
[164] A="Annual number of people reached"
    B  =B$83   <- as written in B164  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1727842.161
    C  =$B$6&"/year"   <- as written in C164  (pattern 2 of 2 in this row)
        values: C=person/year
[165] A="Annual cost" | C="$/year"
    B  =B$39*B164   <- as written in B165  fmt [$$]#,##0
        values: B=71939639.97
[166] A="Annual Impact"
    B  =B$75*B164   <- as written in B166  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1608513.188
    C  =$B$7&"/year"   <- as written in C166  (pattern 2 of 2 in this row)
        values: C=Consumption doubling/year
[167] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B163="ongoing", B165/B$146, B165*((1-(1-B$146)^B163))/(B$146)) - B165*((1-(1-B$146)^(B162-1)))/(B$146))   <- as written in B167  fmt [$$]#,##0
        values: B=1351471526
[168] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$100* IF(B$99<B162,0,IF(B$99>=B163,B167, ( B165*((1-(1-B$146)^B$99))/(B$146) - B165*((1-(1-B$146)^(B162-1)))/(B$146) ) ))   <- as written in B168  fmt [$$]#,##0
        values: B=0
[169] A="NPV of impact over period [assumes steady]"
    B  =(IF(B163="ongoing", B166/B$147, B166*((1-(1-B$147)^B163))/(B$147)) - B166*((1-(1-B$147)^(B162-1)))/(B$147))   <- as written in B169  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=30217829.46
    C  =$B$7   <- as written in C169  (pattern 2 of 2 in this row)
        values: C=Consumption doubling
[170] A="Total vairable costs"
[171] A="Total NPV of variable costs over period"
    B  =B$158+B$167   <- as written in B171  fmt [$$]#,##0
        values: B=1619928656
[174] A="Total discounted costs accounting for chance of success"
[175] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$127+B$140+B$133+B$158+B$167   <- as written in B175  fmt [$$]#,##0
        values: B=1626374332
[176] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$128+B$141+B$134+B$159+B$168   <- as written in B176  fmt [$$]#,##0
        values: B=33784209.27
[177] A="Total expected cost per successful charity" | C="$"
    B  =B175+((1-B$98)/B$98)*B176   <- as written in B177  fmt [$$]#,##0
        values: B=1626374332
[179] A="Total discounted costs and impact over time"
[180] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B177   <- as written in B180  fmt #,##0
        values: B=1626374332
[181] A="Total impact, NPV"
    B  =B$160+B$169   <- as written in B181  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=36220317.58
    C  =$B$7&"s"   <- as written in C181  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[185] A="[OPTIONAL] Costs/savings to governments and other charities"
[186] A="↓ Hidden by default but reveal if you want to use ↓"
[187] A="1. KEY ASSUMPTIONS" [note]
[188] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[189] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[190] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[191] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[193] A="2. NON-CHARITY COSTS" [note]
[194] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[195] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[196] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$6&" per year"   <- as written in A196
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[198] A="3. NON-CHARITY COSTS TIMING"
[199] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[200] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B194*(1-B$116)^(B199-1)   <- as written in B200  fmt [$$]#,##0
        values: B=0
[201] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[202] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B163   <- as written in B202  fmt #,##0
        values: B=ongoing
[203] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B202="ongoing", B195/B$116, B195*((1-(1-B$116)^B202))/(B$116)) - B195*((1-(1-B$116)^(B201-1)))/(B$116))   <- as written in B203  fmt [$$]#,##0
        values: B=0
[204] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$6&" per year"   <- as written in A204
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[205] A="Total variable costs (discounted)" [note] | C="$"
    B  =B196/B$39*B$171*(1-B$146)^B204   <- as written in B205  fmt [$$]#,##0
        values: B=0
[206] A="Total non-charity costs"
    B  =B205+B203+B200   <- as written in B206  fmt [$$]#,##0
        values: B=0
[208] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[209] A="Would this money have been spent anyway?" | B="Yes/no"
[210]
    A:B  =A102   <- as written in A210  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0
[211]
    A:B  =A103   <- as written in A211
        values: A=In case useful: Number yrs until 50%+ ch…, B=never
[212] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[214] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B100/2   <- as written in B214  fmt 0%
        values: B=0.2
[215] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B214*B206   <- as written in B215  fmt [$$]#,##0
        values: B=0
[216] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B206+((1-B$98)/B$98)*B215   <- as written in B216  fmt [$$]#,##0
        values: B=0
[218] A="5. RESULTS"
[219] A="Average consumption in country/location" | C="$"
    B  =(B190*(10^9)*B191)/(B189*(10^6))   <- as written in B219  fmt [$$]#,##0
        values: B=#DIV/0!
[220] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B206*B188/(B189*(10^6))   <- as written in B220  fmt [$$]#,##0.00
        values: B=#DIV/0!
[221] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B220/B219))/ln(2)   <- as written in B221  fmt 0.00000
        values: B=#DIV/0!
[222] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B221*(B189*10^6)   <- as written in B222  fmt 0
        values: B=#DIV/0!
[223] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B222*B$44   <- as written in B223  fmt 0
        values: B=#DIV/0!
[224]
    A  =$B$7&" total cost/benefit"   <- as written in A224  (pattern 1 of 3 in this row)
        values: A=Consumption doubling total cost/benefit
    B  =IF(C224="[DALY]",B223,IF(C224="[Consumption doublings]",B222,"please fill"))   <- as written in B224  (pattern 2 of 3 in this row)  fmt 0
        values: B=please fill
    C  =$B$7   <- as written in C224  (pattern 3 of 3 in this row)
        values: C=Consumption doubling
[225] A="↑ Hidden by default but reveal if you want to use ↑"
[228] A="Results"
[231] A="Timeline check"
[232] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[234] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$232=$B$118,$B$120,IF(C$232>$B$118,IF($B$119>=C$232,B234+$B$122,0),0))   <- as written in C234  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=151428.5714, E=172857.1429, F=194285.7143, G=215714.2857, H=237142.8571, N=280000, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$232=$B$118,$B$120,IF(M$232>$B$118,IF($B$119>=M$232,H234+$B$122,0),0))   <- as written in M234  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=258571.4286
    AK  =IF(AK$232=$B$118,$B$120,IF(AK$232>$B$118,IF($B$119>=AK$232,AI234+$B$122,0),0))   <- as written in AK234  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[235] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$232>=$B$130,IF(C$232<=$B$131,$B$132,0),0)   <- as written in C235  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=280000, P=280000, Q=280000, R=280000, S=280000, T=280000, U=280000, V=280000, W=280000, X=280000, Y=280000, Z=280000, AA=280000, AB=280000, AC=280000, AD=280000, AE=280000, AF=280000, AG=280000, AH=280000, AI=280000, AJ=280000, AK=280000
    I:L  EMPTY (no value, no formula)
[236] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$232>=$B$137,IF(C$232<=$B$138,$B$139,0),0)   <- as written in C236  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[237] A="Total fixed costs"
    B:H,M:AK  =SUM(B234:B236)   <- as written in B237  fmt [$$]#,##0
        values: B=0, C=130000, D=151428.5714, E=172857.1429, F=194285.7143, G=215714.2857, H=237142.8571, M=258571.4286, N=280000, O=280000, P=280000, Q=280000, R=280000, S=280000, T=280000, U=280000, V=280000, W=280000, X=280000, Y=280000, Z=280000, AA=280000, AB=280000, AC=280000, AD=280000, AE=280000, AF=280000, AG=280000, AH=280000, AI=280000, AJ=280000, AK=280000
    I:L  EMPTY (no value, no formula)
[238] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$232=$B$149,$B$152,IF(C$232>$B$149,IF($B$151>=C$232,B238+$B$156,0),0))   <- as written in C238  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=8992454.997, D=17984909.99, E=26977364.99, F=35969819.99, G=44962274.98, H=53954729.98, N=71939639.97, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$232=$B$149,$B$152,IF(M$232>$B$149,IF($B$151>=M$232,H238+$B$156,0),0))   <- as written in M238  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=62947184.98
    AK  =IF(AK$232=$B$149,$B$152,IF(AK$232>$B$149,IF($B$151>=AK$232,AI238+$B$156,0),0))   <- as written in AK238  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[239] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$232>=$B$162,IF(C$232<=$B$163,$B$165,0),0)   <- as written in C239  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=71939639.97, O=71939639.97, P=71939639.97, Q=71939639.97, R=71939639.97, S=71939639.97, T=71939639.97, U=71939639.97, V=71939639.97, W=71939639.97, X=71939639.97, Y=71939639.97, Z=71939639.97, AA=71939639.97, AB=71939639.97, AC=71939639.97, AD=71939639.97, AE=71939639.97, AF=71939639.97, AG=71939639.97, AH=71939639.97, AI=71939639.97, AJ=71939639.97, AK=71939639.97
    I:L  EMPTY (no value, no formula)
[240] A="Total Variable costs"
    B:H,M:AK  =SUM(B238:B239)   <- as written in B240  fmt [$$]#,##0
        values: B=0, C=8992454.997, D=17984909.99, E=26977364.99, F=35969819.99, G=44962274.98, H=53954729.98, M=62947184.98, N=143879279.9, O=71939639.97, P=71939639.97, Q=71939639.97, R=71939639.97, S=71939639.97, T=71939639.97, U=71939639.97, V=71939639.97, W=71939639.97, X=71939639.97, Y=71939639.97, Z=71939639.97, AA=71939639.97, AB=71939639.97, AC=71939639.97, AD=71939639.97, AE=71939639.97, AF=71939639.97, AG=71939639.97, AH=71939639.97, AI=71939639.97, AJ=71939639.97, AK=71939639.97
    I:L  EMPTY (no value, no formula)
[241] A="Total costs"
    B:H,M:AK  =B237+B240   <- as written in B241  fmt [$$]#,##0
        values: B=0, C=9122454.997, D=18136338.56, E=27150222.13, F=36164105.7, G=45177989.27, H=54191872.84, M=63205756.41, N=144159279.9, O=72219639.97, P=72219639.97, Q=72219639.97, R=72219639.97, S=72219639.97, T=72219639.97, U=72219639.97, V=72219639.97, W=72219639.97, X=72219639.97, Y=72219639.97, Z=72219639.97, AA=72219639.97, AB=72219639.97, AC=72219639.97, AD=72219639.97, AE=72219639.97, AF=72219639.97, AG=72219639.97, AH=72219639.97, AI=72219639.97, AJ=72219639.97, AK=72219639.97
    I:L  EMPTY (no value, no formula)
[242] A="Total costs (if successful) discounted"
    B  =B237 + B240   <- as written in B242  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C237*(1-$B$116)^(C$232-1) + C240*(1-$B$146)^(C$232-1)   <- as written in C242  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=9122454.997, D=17410885.02, E=25021644.72, F=31995686.22, G=38371769.77, H=44186573.54, M=49474798.18, N=108328127.4, O=52098495.67, P=50014555.85, Q=48013973.61, R=46093414.67, S=44249678.08, T=42479690.96, U=40780503.32, V=39149283.19, W=37583311.86, X=36079979.39, Y=34636780.21, Z=33251309, AA=31921256.64, AB=30644406.38, AC=29418630.12, AD=28241884.92, AE=27112209.52, AF=26027721.14, AG=24986612.29, AH=23987147.8, AI=23027661.89, AJ=22106555.41
    AK  =AK237/$B$116*(1-$B$116)^(AK$232-1) + AK240/$B$116*(1-$B$146)^(AK$232-1)   <- as written in AK242  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=530557329.9
    I:L  EMPTY (no value, no formula)
[243] A="NPV total costs, if charity successful"
    B  =SUM(B242:AK242)   <- as written in B243  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=1626374332
    C  =IF(ROUND(B243,0)=ROUND(B175,0),"$","ERROR please check formulas are corect")   <- as written in C243  (pattern 2 of 2 in this row)
        values: C=$
[245] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B232>$B$99,0,B237)   <- as written in B245  fmt [$$]#,##0
        values: B=0, C=130000, D=151428.5714, E=172857.1429, F=194285.7143, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[246] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$232>$B$99,0,$B$100*B240)   <- as written in B246  fmt [$$]#,##0
        values: B=0, C=3596981.999, D=7193963.997, E=10790946, F=14387927.99, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[247] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B245:B246)   <- as written in B247  fmt [$$]#,##0
        values: B=0, C=3726981.999, D=7345392.569, E=10963803.14, F=14582213.71, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[248] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B245*(1-$B$116)^(B$232-1) + B246*(1-$B$146)^(B$232-1)   <- as written in B248  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=3726981.999, D=7051576.866, E=10104240.97, F=12901409.43, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK245/$B$116*(1-$B$116)^(AK$232-1) + AK246/$B$146*(1-$B$146)^(AK$232-1)   <- as written in AK248  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[249] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B248:AK248)   <- as written in B249  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=33784209.27
    C  =IF(ROUND(B249,0)=ROUND(B176,0),"$","ERROR please check formulas are corect")   <- as written in C249  (pattern 2 of 2 in this row)
        values: C=$
[251] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$232=$B$149,$B$153,IF(C$232>$B$149,IF($B$151>=C$232,B251+$B$157,0),0))   <- as written in C251  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=201064.1484, D=402128.2969, E=603192.4453, F=804256.5938, G=1005320.742, H=1206384.891, N=1608513.188, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$232=$B$149,$B$153,IF(M$232>$B$149,IF($B$151>=M$232,H251+$B$157,0),0))   <- as written in M251  (pattern 2 of 2 in this row)  fmt #,##0
        values: M=1407449.039
    I:L  EMPTY (no value, no formula)
[252] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$232>=$B$162,IF(C$232<=$B$163,$B$166,0),0)   <- as written in C252
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=1608513.188, O=1608513.188, P=1608513.188, Q=1608513.188, R=1608513.188, S=1608513.188, T=1608513.188, U=1608513.188, V=1608513.188, W=1608513.188, X=1608513.188, Y=1608513.188, Z=1608513.188, AA=1608513.188, AB=1608513.188, AC=1608513.188, AD=1608513.188, AE=1608513.188, AF=1608513.188, AG=1608513.188, AH=1608513.188, AI=1608513.188, AJ=1608513.188, AK=1608513.188
    I:L  EMPTY (no value, no formula)
[253] A="Total impact"
    B:H,M:AK  =SUM(B251:B252)   <- as written in B253
        values: B=0, C=201064.1484, D=402128.2969, E=603192.4453, F=804256.5938, G=1005320.742, H=1206384.891, M=1407449.039, N=3217026.375, O=1608513.188, P=1608513.188, Q=1608513.188, R=1608513.188, S=1608513.188, T=1608513.188, U=1608513.188, V=1608513.188, W=1608513.188, X=1608513.188, Y=1608513.188, Z=1608513.188, AA=1608513.188, AB=1608513.188, AC=1608513.188, AD=1608513.188, AE=1608513.188, AF=1608513.188, AG=1608513.188, AH=1608513.188, AI=1608513.188, AJ=1608513.188, AK=1608513.188
    I:L  EMPTY (no value, no formula)
[254] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C253*(1-$B$147)^(C$232-1)   <- as written in C254  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=201064.1484, D=386043.165, E=555902.1576, F=711554.7617, G=853865.7141, H=983653.3026, M=1101691.699, N=2417426.357, O=1160364.651, P=1113950.065, Q=1069392.063, R=1026616.38, S=985551.7248, T=946129.6558, U=908284.4696, V=871953.0908, W=837074.9672, X=803591.9685, Y=771448.2897, Z=740590.3581, AA=710966.7438, AB=682528.0741, AC=655226.9511, AD=629017.8731, AE=603857.1581, AF=579702.8718, AG=556514.7569, AH=534254.1667, AI=512884, AJ=492368.64
    AK  =AK253/$B$147*(1-$B$147)^(AK$232-1)   <- as written in AK254  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=11816847.36
    I:L  EMPTY (no value, no formula)
[255] A="Total impact, NPV"
    B  =SUM(B254:AK254)   <- as written in B255  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=36220317.58
    C  =IF(ROUND(B255,0)=ROUND(B181,0),$B$7,"ERROR please check formulas are corect")   <- as written in C255  (pattern 2 of 2 in this row)
        values: C=Consumption doubling
[258] A="Result 3 – cost effectiveness, assume sucess"
[259] A="R3: Total cost, assume success" | C="$"
    B  =B$243   <- as written in B259  fmt [$$]#,##0
        values: B=1626374332
[260] A="R3: Total reach of charity, assume success (not discounted)"
    B  =SUM(B$240:AG$240)/B$39   <- as written in B260  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=42332132.95
    C  =$B$6&" reached"   <- as written in C260  (pattern 2 of 2 in this row)
        values: C=person reached
[261] A="R3: Total impact, assume success"
    B  =B181   <- as written in B261  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=36220317.58
    C  =$B$7&"s"   <- as written in C261  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[262] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =B261/(B259/1000)   <- as written in B262  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=22.27059102
    C  =$B$7&"s/$1000"   <- as written in C262  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/$1000
[263] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B259/B261   <- as written in B263  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=44.90226592
    C  ="$/"&$B$7   <- as written in C263  (pattern 2 of 2 in this row)
        values: C=$/Consumption doubling
[266] A="** Result 4 – cost effectiveness FINAL RESULT **"
[267] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$243+((1-B$98)/B$98)*B$249   <- as written in B267  fmt [$$]#,##0
        values: B=1626374332
[268] A="R4: Total impact"
    B  =B181   <- as written in B268  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=36220317.58
    C  =$B$7&"s"   <- as written in C268  (pattern 2 of 2 in this row)
        values: C=Consumption doublings
[269] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B268/(B267/1000)   <- as written in B269  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=22.27059102
    C  =$B$7&"s/$1000"   <- as written in C269  (pattern 2 of 2 in this row)
        values: C=Consumption doublings/$1000
[270] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B267/B268   <- as written in B270  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=44.90226592
    C  ="$/"&$B$7   <- as written in C270  (pattern 2 of 2 in this row)
        values: C=$/Consumption doubling
```
