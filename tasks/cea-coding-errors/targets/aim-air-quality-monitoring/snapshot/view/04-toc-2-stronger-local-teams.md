# ToC #2 Stronger local teams 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
[2] A="Description of intervention"
[3] A="Here, we model the effect of this charity increasing the likelihood of (already-funded) local groups being successful with their advocacy efforts." | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
[4] A="Beneficiary – this CEA models the costs effect and reach per:" [note] | B="person" | I="1. Add your best guess 90% confidence intervals." [note]
[5] A="Impact – this CEA models the impact in terms of:" | B="DALYs" | I="2. Nice but not required if midpoint equals Column B." [note]
[6] I="3. Column K should match formulas in Column B." [note]
[7] I="4. Compare assumptions between spreadsheets." [note]
[8] A="Costs of intervention"
[10] A="1. FIXED COSTS"
[11] A="Fixed costs in [first] year [Suggest: $130,000]" | C="$/year" | D="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k"
    B,I  entered values: B=130000, I=60000  fmt [$$]#,##0
    J  =IF(I11="","", B11+(B11-I11))   <- as written in J11  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=200000
    K  =IF(($J11-$I11)=0,B11, NORMINV(rand(), AVERAGE($B11,(I11+J11)/2), (($J11-$I11)/(1.96*2))))   <- as written in K11  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=105344.8203
    L  =(I11+J11)/2   <- as written in L11  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=130000
    E:H  EMPTY (no value, no formula)
[12] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$/year" | D="Making this a bit smaller than the default. It's a big guess but my sense is that this charity won't need a massive budget."
    B,I  entered values: B=200000, I=120000  fmt [$$]#,##0
    J  =IF(I12="","", B12+(B12-I12))   <- as written in J12  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=280000
    K  =IF(($J12-$I12)=0,B12, NORMINV(rand(), AVERAGE($B12,(I12+J12)/2), (($J12-$I12)/(1.96*2))))   <- as written in K12  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=136799.0146
    L  =(I12+J12)/2   <- as written in L12  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=200000
    E:H  EMPTY (no value, no formula)
[13] A="Total additional upfront fixed costs before reaching scale [Normally: $0]" | C="$/year" | D="guess. $50,000 to develop bootcamp training materials and course structure and $10,000 on outreach / recruitment"
    B,I  entered values: B=60000, I=0  fmt [$$]#,##0
    J  =IF(I13="","", B13+(B13-I13))   <- as written in J13  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=120000
    K  =IF(($J13-$I13)=0,B13, NORMINV(rand(), AVERAGE($B13,(I13+J13)/2), (($J13-$I13)/(1.96*2))))   <- as written in K13  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=93317.98842
    L  =(I13+J13)/2   <- as written in L13  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=60000
    E:H  EMPTY (no value, no formula)
[15] A="Support staff costs"
[16] A="Support staff annual salary" | C="$/staff member" | D="think this is roughly what the ILO stats for "professional" salary states for UK. - check later"
    B  entered values: B=50000  fmt [$$]#,##0
    J  =IF(I16="","", B16+(B16-I16))   <- as written in J16  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J16-$I16)=0,B16, NORMINV(rand(), AVERAGE($B16,(I16+J16)/2), (($J16-$I16)/(1.96*2))))   <- as written in K16  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=50000
    L  =(I16+J16)/2   <- as written in L16  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
    E:I  EMPTY (no value, no formula)
[17] A="Number of support staff"
    B  entered values: B=4  fmt #,##0
    J  =IF(I17="","", B17+(B17-I17))   <- as written in J17  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J17-$I17)=0,B17, NORMINV(rand(), AVERAGE($B17,(I17+J17)/2), (($J17-$I17)/(1.96*2))))   <- as written in K17  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=4
    L  =(I17+J17)/2   <- as written in L17  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
    C:I  EMPTY (no value, no formula)
[18] A="Total fixed cost for staff" | C="$/year"
    B  =B16*B17   <- as written in B18  fmt [$$]#,##0
        values: B=200000
[20] A="2. VARIABLE CHARITY COSTS"
[21] A="Materials required for support"
[22] A="Variable charity cost per year" | C="$/local team/year"
    B  entered values: B=0  fmt [$$]#,##0
[23] A="Total charity varible costs per person reached" | C="$/local team/year"
    B  =B22/B100   <- as written in B23  (pattern 1 of 3 in this row)  fmt [$$]#,##0.0000
        values: B=0
    K  =K16+IF(#REF!="",0,K17/#REF!)   <- as written in K23  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=#REF!
    L  =(I23+J23)/2   <- as written in L23  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[25] A="Note: costs to government (or other charities) are captured in the section below (not here)"
[27] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[28] A="Total fixed costs in year 1" | C="$/year"
    B  =B11   <- as written in B28  fmt [$$]#,##0
        values: B=130000
[29] A="Total fixed costs when at scale" | C="$/year"
    B  =B12+B18   <- as written in B29  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=400000
    K  =K12   <- as written in K29  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=136799.0146
    L  =(I29+J29)/2   <- as written in L29  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[30] C="$/year"
    A  ="Total variable cost per "&$B$4   <- as written in A30  (pattern 1 of 3 in this row)
        values: A=Total variable cost per person
    B,K  =B23   <- as written in B30  (pattern 2 of 3 in this row)  fmt [$$]#,##0.000
        values: B=0, K=#REF!
    L  =(I30+J30)/2   <- as written in L30  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[33]
    A  ="Effects per "&$B$4   <- as written in A33
        values: A=Effects per person
[34] A="Key assumptions / data"
[35] A="One year of doubled consumption to DALYs [fixed]" | C="ratio"
    B  =1/2.5   <- as written in B35  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.4
    I  entered values: I=0.1  fmt #,##0.000
    J  =IF(I35="","", B35+(B35-I35))   <- as written in J35  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: J=0.7
    K  =IF(($J35-$I35)=0,B35, NORMINV(rand(), AVERAGE($B35,(I35+J35)/2), (($J35-$I35)/(1.96*2))))   <- as written in K35  (pattern 3 of 4 in this row)  fmt 0.000
        values: K=0.4673449522
    L  =(I35+J35)/2   <- as written in L35  (pattern 4 of 4 in this row)
        values: L=0.4
    D:H  EMPTY (no value, no formula)
[36] A="Discount rate for impacts [1.4% for health, 4% for icome/other]" | C="% discounted"
    B,I  entered values: B=0.014, I=0.01  fmt 0.0%
    J  =IF(I36="","", B36+(B36-I36))   <- as written in J36  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.018
    K  =IF(($J36-$I36)=0,B36, NORMINV(rand(), AVERAGE($B36,(I36+J36)/2), (($J36-$I36)/(1.96*2))))   <- as written in K36  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.01452464629
    L  =(I36+J36)/2   <- as written in L36  (pattern 3 of 3 in this row)
        values: L=0.014
    D:H  EMPTY (no value, no formula)
[38] A="Health effect of the intervention (ToC #2)"
[39] A="Expected PM2.5 decrease due to improved AQ monitoring"
[40] A="Average baseline PM2.5 in urban areas globally" | C="µg / m3" | D="2019 urban annual global average" | E="https://data.who.int/indicators/i/87345F3/F810947"
    B  ='ToC #1 More local groups'!B38   <- as written in B40  fmt #,##0.0
        values: B=32.9
[41] A="Adjustment for promising target cities" | C="% multiplier" | D="target cities will have higher PM2.5 than non target cities"
    B  ='ToC #1 More local groups'!B39   <- as written in B41  fmt 0%
        values: B=0.2
[42] A="Estimated average baseline PM2.5 in target cities" | C="µg / m3"
    B  =B40*(1+B41)   <- as written in B42  fmt #,##0.00
        values: B=39.48
[43] A="Expected reduction in PM2.5 due to monitoring if successful" | C="µg / m3" | D="Note that the paper has a range of estimates based on modeling choices. Some are much larger than this. We're leaning conservative. Update: Andrea La Nauze confirmed via email that the "-3.9 µg/m^3" figure is a cumulative, per year reduction post monitor installation. That means that treating it as a one-off reduction (as we are doing) is very likely underestimating the effect." | E="(Jha and La Nauze, 2022) Table S2"
    B  ='ToC #1 More local groups'!B41   <- as written in B43  fmt #,##0.0
        values: B=3.9
[44] A="Internal validity adjustment" | C="% multiplier"
    B  ='ToC #1 More local groups'!B42   <- as written in B44  fmt 0%
        values: B=0.7
[45] A="External validity adjustment" | C="% multiplier"
    B  ='ToC #1 More local groups'!B43   <- as written in B45  fmt 0%
        values: B=0.85
[46] A="Discounted effect size" | C="µg / m3"
    B  =B43*B44*B45   <- as written in B46  fmt #,##0.00
        values: B=2.3205
[47] A="Baseline chance of each local team that receives EPIC funding successfully triggers PM2.5 reductions" | C="%" | D="Assumption that teams successfully carry out AQ monitoring and advocacy activities that result in decreases in PM2.5"
    B  ='ToC #1 More local groups'!B45   <- as written in B47  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2
    J  =IF(I47="","", B47+(B47-I47))   <- as written in J47  (pattern 2 of 4 in this row)  fmt 0%
        values: J=
    K  =IF(($J47-$I47)=0,B47, NORMINV(rand(), AVERAGE($B47,(I47+J47)/2), (($J47-$I47)/(1.96*2))))   <- as written in K47  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.2
    L  =(I47+J47)/2   <- as written in L47  (pattern 4 of 4 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[48] A="Average expected treatment effect on PM2.5 reduction per grantee" | C="µg / m3" | D="this requires assumption of linear relationship between PM2.5 and DALY burden to hold, which is not true (though good enough for levels <100 µg/m3)"
    B  =B46*B47   <- as written in B48  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=0.4641
    J  =IF(I48="","", B48+(B48-I48))   <- as written in J48  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J48-$I48)=0,B48, NORMINV(rand(), AVERAGE($B48,(I48+J48)/2), (($J48-$I48)/(1.96*2))))   <- as written in K48  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=0.4641
    L  =(I48+J48)/2   <- as written in L48  (pattern 4 of 4 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[49] A="Estimated average expected reduction in PM2.5" | C="% reduction"
    B  =B48/B42   <- as written in B49  fmt 0.0%
        values: B=0.01175531915
[50] A="Estimated DALYs attributable to PM2.5"
[51] A="Total DALYs attributable to PM2.5 globally (2021)" | C="DALYs/year" | D="2021 GBD data" | E="https://vizhub.healthdata.org/gbd-results/"
    B  entered values: B=120004672  fmt #,##0
[52] A="Global population (2021)" | C="people" | D="2021 OWiD estimate" | E="https://ourworldindata.org/grapher/population?time=1960..latest"
    B  entered values: B=7950000000  fmt #,##0
[53] A="Average DALYs per person attributable to PM2.5 (globally)" | C="DALY/person/year"
    B  =B51/B52   <- as written in B53  fmt #,##0.000
        values: B=0.0150949273
[54] A="Adjustment for burden in likely target cities" | C="% multiplier" | D="Guess. Could be higher, could probably be imprved later by looking at some country comparisons"
    B  ='ToC #1 More local groups'!B52   <- as written in B54  fmt 0%
        values: B=0.3
[55] A="Estimated average DALYs per person attributable to PM2.5 in potential target cities" | C="DALY/person/year"
    B  =B53*(1+B54)   <- as written in B55  fmt #,##0.000
        values: B=0.01962340549
[56] A="Expected DALY reduction due to decreased PM2.5"
[57] A="Estimated DALY burden reduction due to reduced PM2.5 per person" | C="DALYs/person/year"
    B  =B49*B55   <- as written in B57  (pattern 1 of 4 in this row)  fmt #,##0.0000
        values: B=0.0002306793943
    J  =IF(I57="","", B57+(B57-I57))   <- as written in J57  (pattern 2 of 4 in this row)  fmt 0%
        values: J=
    K  =IF(($J57-$I57)=0,B57, NORMINV(rand(), AVERAGE($B57,(I57+J57)/2), (($J57-$I57)/(1.96*2))))   <- as written in K57  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.0002306793943
    L  =(I57+J57)/2   <- as written in L57  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[58] A="Effect of the charity"
[59] A="% increase in the likelihood of the local group's advocacy success due to this charity's support" | C="%" | D="Big guess"
    B  entered values: B=0.1  fmt 0%
[60] A="Implied increase in the probability of successful change" | C="pp" | D="Converted into a percentage point increase"
    B  =B47*B59   <- as written in B60  fmt 0.0%
        values: B=0.02
[62] A="Interim effect size"
[63] A="Estimated DALY burden reduction attributable to charity" | C="DALYs/year"
    B  =B57*B59   <- as written in B63  fmt #,##0.000000
        values: B=2.306793943e-05
[65] A="Timing of effect"
[66] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | C="years" | D="A guess. Interpretation = the number of years by which the local group will counterfactually speed up mitigation activities. For comparison, GiveWell also assumed a 7-year speed-up for a grant related to lead regulation https://docs.google.com/spreadsheets/d/1x0BchpoMphvAqSe71hJqM2gBByeRIf2oaz3WGVrVdow/edit?gid=1344390889#gid=1344390889"
    B  entered values: B=7
    J  =IF(I66="","", B66+(B66-I66))   <- as written in J66  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J66-$I66)=0,B66, NORMINV(rand(), AVERAGE($B66,(I66+J66)/2), (($J66-$I66)/(1.96*2))))   <- as written in K66  (pattern 2 of 3 in this row)
        values: K=7
    L  =(I66+J66)/2   <- as written in L66  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[67] A="Years before the monitoring --> action" | C="years" | D="Jha and La Nauze detects change since year 2 which is rather surprising. In Uganda case, it took 5 years since the birth of AirQo til air quality mentioned in Uganda National Development Plan and another four years for standards to be enacted. We assume that, with support, these periods will shorten."
    B  entered values: B=6
[68] A="Years from action --> health benefit" | C="years" | D="Most health-related DALYs due to PM2.5 are delayed/chronic - though there is also a big contribution to under-5 mortality. Guessing 10 years on average, but very uncertain."
    B  entered values: B=10
[69] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  =B67+B68   <- as written in B69  (pattern 1 of 4 in this row)
        values: B=16
    J  =IF(I69="","", B69+(B69-I69))   <- as written in J69  (pattern 2 of 4 in this row)
        values: J=
    K  =IF(($J69-$I69)=0,B69, NORMINV(rand(), AVERAGE($B69,(I69+J69)/2), (($J69-$I69)/(1.96*2))))   <- as written in K69  (pattern 3 of 4 in this row)
        values: K=16
    L  =(I69+J69)/2   <- as written in L69  (pattern 4 of 4 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[70] C="DALYs per person"
    A  ="Value of impact in year of intervention (discounted), per "&$B$4   <- as written in A70  (pattern 1 of 5 in this row)
        values: A=Value of impact in year of intervention …
    B  =IF(B66="ongoing", B63/B$36, B63*((1-(1-B$36)^B66))/(B$36)) *(1-B$36)^(B69)   <- as written in B70  (pattern 2 of 5 in this row)  fmt #,##0.00000
        values: B=0.0001235779168
    D  ="Equivalent to "&round(B70/B63,2)&" years of (non-discounted) impact"   <- as written in D70  (pattern 3 of 5 in this row)
        values: D=Equivalent to 5.36 years of (non-discoun…
    K  =IF(K66="ongoing", #REF!/K$36, #REF!*((1-(1-K$36)^K66))/(K$36)) *(1-K$36)^(K69)   <- as written in K70  (pattern 4 of 5 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I70+J70)/2   <- as written in L70  (pattern 5 of 5 in this row)
        values: L=0
    E:J  EMPTY (no value, no formula)
[73] A="↓ Some useful formulas for combining estimates: hide or delet this section below if not using it ↓"
[74] A="Combining estimates"
[75] A="Weight 1"
    B  entered values: B=0.3  fmt 0%
[76] A="Weight 2"
    B  entered values: B=0.4  fmt 0%
[77] A="Etc"
    B  entered values: B=0.2  fmt 0%
[78] A="Value 1"
    B  entered values: B=99999  fmt #,##0
[79] A="Value 2"
    B  entered values: B=999  fmt #,##0
[80] A="Etc"
    B  entered values: B=9  fmt #,##0
[81] A="Weighted average"
    B  =AVERAGE.WEIGHTED(B78:B80,B75:B77)   <- Google-only formula recovered from the export wrapper, as in B81; the stored result is all the export keeps  fmt #,##0
        values: B=33779
[82] A="Weighted geometric average (alternative version)" [note]
    B  =10^(( B75*LOG10(B78) + B76*LOG(B79) + B77*LOG(B80)) / SUM(B75,B76,B77))   <- as written in B82  fmt #,##0
        values: B=1628.76837
[84] A="Costs/Disbenefits to beneficiaries"
[85] C="DALYs/person/year" | D="unlikely any harms from this itnervention"
    A  ="Health disbenefits per "&$B$4&" per year"   <- as written in A85  (pattern 1 of 2 in this row)
        values: A=Health disbenefits per person per year
    B  entered values: B=0  fmt #,##0.00
    L  =(I85+J85)/2   <- as written in L85  (pattern 2 of 2 in this row)
        values: L=0
    E:K  EMPTY (no value, no formula)
[86] A="Cost per beneficiary per year [Optional, delete if a DALY/$ CEA]" [note] | C="$/person/year"
    B  entered values: B=0  fmt [$$]#,##0.00
    L  =(I86+J86)/2   <- as written in L86
        values: L=0
[88] A="Total impact per person per year"
[89] A="Total net impact per person per year" | C="DALYs/person/year"
    B  =B70-B85   <- as written in B89  (pattern 1 of 3 in this row)  fmt #,##0.00000
        values: B=0.0001235779168
    K  =K70+#REF!-K85   <- as written in K89  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I89+J89)/2   <- as written in L89  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[92] A="Reach of intervention"
[94]
    A  ="Number of "&$B$4&"s can reach a year when at scale"   <- as written in A94
        values: A=Number of persons can reach a year when …
[95] A="Number of new year-1 local groups charity can support each year" | C="groups" | D="A guess"
    B  entered values: B=15  fmt #,##0
[96] A="Size of population represented by each local group (ie size of city they will work in)" | C="people" | D="We assume that each local group will be able to represent and affect the population of a city. (Note that this may be an underestimate - EPIC aims for country-level effects.) We generate this estimate by calculating the geometric average of the populations of the largest cities in the top 20 countries in our geographic assessment."
    B  =Cities!C24   <- as written in B96  fmt #,##0
        values: B=1613307.549
[97] A="Total population reached by local groups the charity would work with" | C="people/year"
    B  =B95*B96   <- as written in B97  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=24199613.23
    K  =#REF!*#REF!   <- as written in K97  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I97+J97)/2   <- as written in L97  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[99]
    A  ="Total number of "&$B$4&"s can reach a year when at scale"   <- as written in A99
        values: A=Total number of persons can reach a year…
[100] C="people/year"
    A  ="Number of "&$B$4&"s reached per year, at scale"   <- as written in A100  (pattern 1 of 3 in this row)
        values: A=Number of persons reached per year, at s…
    B,K  =B97   <- as written in B100  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=24199613.23, K=#REF!
    L  =(I100+J100)/2   <- as written in L100  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[103] A="Interim Result 1 – cost effectiveness, at scale, assume success, ignoring counterfactuals"
[104] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$29+B$30*B105   <- as written in B104  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=400000, K=#REF!
    L  =(I104+J104)/2   <- as written in L104  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[105] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B,K  =B100   <- as written in B105  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=24199613.23, K=#REF!
    C  =$B$4&"s/year"""   <- as written in C105  (pattern 2 of 3 in this row)
        values: C=persons/year"
    L  =(I105+J105)/2   <- as written in L105  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[106] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B,K  =B$89*B105   <- as written in B106  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2990.537789, K=#REF!
    C  =$B$5&"/year"   <- as written in C106  (pattern 2 of 3 in this row)
        values: C=DALYs/year
    L  =(I106+J106)/2   <- as written in L106  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[107] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B106/(B104/1000)   <- as written in B107  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7.476344474, K=#REF!
    C  =$B$5&"/$1000"   <- as written in C107  (pattern 2 of 3 in this row)
        values: C=DALYs/$1000
    L  =(I107+J107)/2   <- as written in L107  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[108] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B104/B106   <- as written in B108  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=133.7552066
    C  ="$/"&$B$5   <- as written in C108  (pattern 2 of 2 in this row)
        values: C=$/DALYs
[111] A="Tractability & counterfactuals"
[112] A="Probability of success etc"
[113] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%" | D="charity actions itself are direct delivery of training etc, tractability of local teams influencing the desired outcomes are already accounted for in effects section"
    B  entered values: B=1  fmt 0%
[114] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=4
[115] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0.4  fmt 0%
[116] A="Counterfactuals due to change happening anyway"
[117] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="Setting this as 0 because we're already modeling the years of counterfactual speedup. (Also, this formula gets tricky because we're not modeling one policy change but many changes over many years.)"
    B  entered values: B=0  fmt 0%
[118] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B117)),"never")   <- as written in B118  fmt 0.0
        values: B=never
[119] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B114&"yrs"   <- as written in A119  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B117)^B114   <- as written in B119  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0
[120] C="%"
    A  =" In case useful: Total prob. change happens within "&B114&"yrs"   <- as written in A120  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B113)*(1-B117)^B114   <- as written in B120  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=1
[121]
    A  ="Counterfactuals due to treating "&B4&"s who would get treatment anyway"   <- as written in A121
        values: A=Counterfactuals due to treating persons …
[122] A="Percent reached who would receive treatment if no new charity" | D="← something like this should be in the CEA. Not sure where. This line has not been integrated into calculations yet."
    B  entered values: B=0  fmt 0.0%
[124] A="Interim Result 2 – cost effectiveness, at scale"
[125] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B126)   <- as written in B125  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=7.476344474
    C  =$B$5&"/$1000"   <- as written in C125  (pattern 2 of 2 in this row)
        values: C=DALYs/$1000
[126]
    A  ="R2: Cost effectiveness per year, at scale in year "&B114&" ($/Impact)"   <- as written in A126  (pattern 1 of 3 in this row)
        values: A=R2: Cost effectiveness per year, at scal…
    B  =B$108*1/(B$113*(1-B$119))   <- as written in B126  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: B=133.7552066
    C  ="$/"&$B$5   <- as written in C126  (pattern 3 of 3 in this row)
        values: C=$/DALYs
[130] A="Timing to scale and discounting"
[131] A="This section provide a check on the timeline, below. The timeline is easier to read and understand and should give the same result. As such keep some of the calcualtions here hidden."
[133] A="Timing for fixed costs"
[134] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
    B  entered values: B=0.04  fmt 0.0%
[135] A="Period [1] – scaling costs"
[136] A="Cost period begins in year __ [fixed]" | C="Year"
    B  entered values: B=1  fmt #,##0
[137] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
    B  entered values: B=3  fmt #,##0
[138] A="Costs at period start" | C="$" | E="-"
    B  =B$28   <- as written in B138  fmt [$$]#,##0
        values: B=130000
[139] A="Costs at period end" | C="$"
    B  =B$29   <- as written in B139  fmt [$$]#,##0
        values: B=400000
[140] A="Step1: Increase per year" | C="$"
    B  =(B139-B138)/(B137-B136)   <- as written in B140  fmt [$$]#,##0
        values: B=135000
[141] A="Step2: Total length of period" | C="years"
    B  =B137-B136+1   <- as written in B141  fmt #,##0.00
        values: B=3
[142] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$134)^B141   <- as written in B142  fmt 0.00%
        values: B=0.884736
[143] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B138*((1-B142)) + B140*((1-B142)/(B$134)-1-(B141-1)*B142)) /(B$134))   <- as written in B143  fmt [$$]#,##0
        values: B=753040
[144] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B143*(1-B$134)^(B136-1)   <- as written in B144  fmt [$$]#,##0
        values: B=753040
[145] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B138*((1-(1-B$134)^(B137-B136+1))) + ((B139-B138)/(B137-B136))*((1-(1-B$134)^(B137-B136+1))/(B$134)-1-((B137-B136+1)-1)*(1-B$134)^(B137-B136+1))) /(B$134)) *(1-B$134)^(B136-1)   <- as written in B145  fmt [$$]#,##0
        values: B=753040
[146] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$114<B136,0, IF(B$114>B137,B145, ((B138*((1-(1-B$134)^(B$114-B136+1))) + B140*((1-(1-B$134)^(B$114-B136+1))/(B$134)-1-((B$114-B136+1)-1)*(1-B$134)^(B$114-B136+1))) /(B$134)) *(1-B$134)^(B136-1) ))   <- as written in B146  fmt [$$]#,##0
        values: B=753040
[147] A="Period [2] – ongoing costs"
[148] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
    B  =B$137+1   <- as written in B148  fmt #,##0
        values: B=4
[149] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year" | D="modelling charity as existing for 8 years only if successful, as long-term impacts highly uncertain"
    B  entered values: B=8
[150] A="Costs each year over period are" | C="$/year"
    B  =B$29   <- as written in B150  fmt [$$]#,##0
        values: B=400000
[151] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B149="ongoing", B150/B$134, B150*((1-(1-B$134)^B149))/(B$134)) - B150*((1-(1-B$134)^(B148-1)))/(B$134))   <- as written in B151  fmt [$$]#,##0
        values: B=1633464.21
[152] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$114<B148,0,IF(B$114>=B149,B151, ( B150*((1-(1-B$134)^B$114))/(B$134) - B150*((1-(1-B$134)^(B148-1)))/(B$134) )))   <- as written in B152  fmt [$$]#,##0
        values: B=353894.4
[154] A="Fixed costs: Other – one off costs"
    B  =IF(B$13=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B154  fmt #,##0
        values: B=
[155] A="Costs are spread out starting in year __" | C="Year"
    B  entered values: B=2
[156] A="Costs are spread out ending in year __" | C="Year"
    B  entered values: B=2
[157] A="Costs each year over period are"
    B  =B$13/(B156-B155+1)   <- as written in B157  fmt [$$]#,##0
        values: B=60000
[158] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B156="ongoing", B157/B$134, B157*((1-(1-B$134)^B156))/(B$134)) - B157*((1-(1-B$134)^(B155-1)))/(B$134))   <- as written in B158  fmt [$$]#,##0
        values: B=57600
[159] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$114<B155,0,IF(B$114>=B156,B158, ( #REF!*((1-(1-B$134)^B$114))/(B$134) - #REF!*((1-(1-B$134)^(B155-1)))/(B$134) )))   <- as written in B159  fmt [$$]#,##0
        values: B=57600
[161] A="Timing for impacts and variable costs"
[162] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%"
[163] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%"
[164] A="Effective discount rate, for costs over time" [note]
    B  =B$134   <- as written in B164  fmt 0.0%
        values: B=0.04
[165] A="Effective discount rate, for impacts over time"
    B  =B$36+B$117-(B162+B163)   <- as written in B165  fmt 0.0%
        values: B=0.014
[166] A="Period [1] – initial scaling [scale increases each year]"
[167] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
    B  entered values: B=0  fmt #,##0
[168] A="Number of people reached in first year of period 1 [suggest: 0]" [note] | C="People"
    B  entered values: B=0  fmt #,##0
[169] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
    B  entered values: B=5  fmt #,##0
[170] A="Cost in first year of period"
    B  =B168*$B$23   <- as written in B170  fmt [$$]#,##0
        values: B=0
[171] A="Impact in frist year of period"
    B  =B168*B$89   <- as written in B171  fmt #,##0
        values: B=0
[172]
    A  ="Additional "&$B$4&"s reached per year when at scale"   <- as written in A172  (pattern 1 of 3 in this row)
        values: A=Additional persons reached per year when…
    B  =B$100   <- as written in B172  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=24199613.23
    C  =$B$4&"/year"   <- as written in C172  (pattern 3 of 3 in this row)
        values: C=person/year
[173]
    A  ="Additional "&$B$4&"s reached each year when scaling"   <- as written in A173  (pattern 1 of 3 in this row)
        values: A=Additional persons reached each year whe…
    B  =(B172-B168)/(B169-B167)   <- as written in B173  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=4839922.646
    C  =$B$4&"/year"   <- as written in C173  (pattern 3 of 3 in this row)
        values: C=person/year
[174] A="Additional cost each year when scaling" | C="$/year"
    B  =B$30*B173   <- as written in B174  fmt [$$]#,##0
        values: B=0
[175] A="Additional impact each year when scaling"
    B  =B$89*B173   <- as written in B175  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=598.1075579
    C  =$B$5&"/year"   <- as written in C175  (pattern 2 of 2 in this row)
        values: C=DALYs/year
[176] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B170*((1-(1-B$164)^(B169-B167+1))) + B174*((1-(1-B$164)^(B169-B167+1))/(B$164)-1-((B169-B167+1)-1)*(1-B$164)^(B169-B167+1))) /(B$164)) *(1-B$164)^(B167-1)   <- as written in B176  fmt [$$]#,##0
        values: B=0
[177] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B115* IF(B$114<B167,0, IF(B$114>B169,B176, ((B$30*B168*((1-(1-B$164)^(B$114-B167+1))) + B174*((1-(1-B$164)^(B$114-B167+1))/(B$164)-1-((B$114-B167+1)-1)*(1-B$164)^(B$114-B167+1))) /(B$164)) *(1-B$164)^(B167-1) ))   <- as written in B177  fmt [$$]#,##0
        values: B=0
[178] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B171*((1-(1-B$165)^(B169-B167+1))) + B175*((1-(1-B$165)^(B169-B167+1))/(B$165)-1-((B169-B167+1)-1)*(1-B$165)^(B169-B167+1))) /(B$165)) *(1-B$165)^(B167-1)   <- as written in B178  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8641.909171
    C  =$B$5   <- as written in C178  (pattern 2 of 2 in this row)
        values: C=DALYs
[179] A="Period [2] – running at scale [scale is now constant each year]"
[180] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
    B  =B$169+1   <- as written in B180  fmt #,##0
        values: B=6
[181] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  =B$149   <- as written in B181  fmt #,##0
        values: B=8
[182] A="Annual number of people reached"
    B  =B$100   <- as written in B182  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=24199613.23
    C  =$B$4&"/year"   <- as written in C182  (pattern 2 of 2 in this row)
        values: C=person/year
[183] A="Annual cost" | C="$/year"
    B  =B$30*B182   <- as written in B183  fmt [$$]#,##0
        values: B=0
[184] A="Annual Impact"
    B  =B$89*B182   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2990.537789
    C  =$B$5&"/year"   <- as written in C184  (pattern 2 of 2 in this row)
        values: C=DALYs/year
[185] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B181="ongoing", B183/B$164, B183*((1-(1-B$164)^B181))/(B$164)) - B183*((1-(1-B$164)^(B180-1)))/(B$164))   <- as written in B185  fmt [$$]#,##0
        values: B=0
[186] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$115* IF(B$114<B180,0,IF(B$114>=B181,B185, ( B183*((1-(1-B$164)^B$114))/(B$164) - B183*((1-(1-B$164)^(B180-1)))/(B$164) ) ))   <- as written in B186  fmt [$$]#,##0
        values: B=0
[187] A="NPV of impact over period [assumes steady]"
    B  =(IF(B181="ongoing", B184/B$165, B184*((1-(1-B$165)^B181))/(B$165)) - B184*((1-(1-B$165)^(B180-1)))/(B$165))   <- as written in B187  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8244.433416
    C  =$B$5   <- as written in C187  (pattern 2 of 2 in this row)
        values: C=DALYs
[188] A="Total vairable costs"
[189] A="Total NPV of variable costs over period"
    B  =B$176+B$185   <- as written in B189  fmt [$$]#,##0
        values: B=0
[192] A="Total discounted costs accounting for chance of success"
[193] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$145+B$158+B$151+B$176+B$185   <- as written in B193  fmt [$$]#,##0
        values: B=2444104.21
[194] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$146+B$159+B$152+B$177+B$186   <- as written in B194  fmt [$$]#,##0
        values: B=1164534.4
[195] A="Total expected cost per successful charity" | C="$"
    B  =B193+((1-B$113)/B$113)*B194   <- as written in B195  fmt [$$]#,##0
        values: B=2444104.21
[197] A="Total discounted costs and impact over time"
[198] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B195   <- as written in B198  fmt #,##0
        values: B=2444104.21
[199] A="Total impact, NPV"
    B  =B$178+B$187   <- as written in B199  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16886.34259
    C  =$B$5   <- as written in C199  (pattern 2 of 2 in this row)
        values: C=DALYs
[203] A="[OPTIONAL] Costs/savings to governments and other charities"
[204] A="↓ Hidden by default but reveal if you want to use ↓"
[205] A="1. KEY ASSUMPTIONS" [note]
[206] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[207] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[208] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[209] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[211] A="2. NON-CHARITY COSTS" [note]
[212] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[213] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[214] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$4&" per year"   <- as written in A214
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[216] A="3. NON-CHARITY COSTS TIMING"
[217] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[218] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B212*(1-B$134)^(B217-1)   <- as written in B218  fmt [$$]#,##0
        values: B=0
[219] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[220] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B181   <- as written in B220  fmt #,##0
        values: B=8
[221] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B220="ongoing", B213/B$134, B213*((1-(1-B$134)^B220))/(B$134)) - B213*((1-(1-B$134)^(B219-1)))/(B$134))   <- as written in B221  fmt [$$]#,##0
        values: B=0
[222] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$4&" per year"   <- as written in A222
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[223] A="Total variable costs (discounted)" [note] | C="$"
    B  =B214/B$30*B$189*(1-B$164)^B222   <- as written in B223  fmt [$$]#,##0
        values: B=#DIV/0!
[224] A="Total non-charity costs"
    B  =B223+B221+B218   <- as written in B224  fmt [$$]#,##0
        values: B=#DIV/0!
[226] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[227] A="Would this money have been spent anyway?" | B="Yes/no"
[228]
    A:B  =A117   <- as written in A228  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0
[229]
    A:B  =A118   <- as written in A229
        values: A=In case useful: Number yrs until 50%+ ch…, B=never
[230] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[232] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B115/2   <- as written in B232  fmt 0%
        values: B=0.2
[233] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B232*B224   <- as written in B233  fmt [$$]#,##0
        values: B=#DIV/0!
[234] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B224+((1-B$113)/B$113)*B233   <- as written in B234  fmt [$$]#,##0
        values: B=#DIV/0!
[236] A="5. RESULTS"
[237] A="Average consumption in country/location" | C="$"
    B  =(B208*(10^9)*B209)/(B207*(10^6))   <- as written in B237  fmt [$$]#,##0
        values: B=#DIV/0!
[238] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B224*B206/(B207*(10^6))   <- as written in B238  fmt [$$]#,##0.00
        values: B=#DIV/0!
[239] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B238/B237))/ln(2)   <- as written in B239  fmt 0.00000
        values: B=#DIV/0!
[240] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B239*(B207*10^6)   <- as written in B240  fmt 0
        values: B=#DIV/0!
[241] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B240*B$35   <- as written in B241  fmt 0
        values: B=#DIV/0!
[242]
    A  =$B$5&" total cost/benefit"   <- as written in A242  (pattern 1 of 3 in this row)
        values: A=DALYs total cost/benefit
    B  =IF(C242="[DALY]",B241,IF(C242="[Consumption doublings]",B240,"please fill"))   <- as written in B242  (pattern 2 of 3 in this row)  fmt 0
        values: B=please fill
    C  =$B$5   <- as written in C242  (pattern 3 of 3 in this row)
        values: C=DALYs
[243] A="↑ Hidden by default but reveal if you want to use ↑"
[246] A="Results"
[249] A="Timeline check"
[250] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[252] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$250=$B$136,$B$138,IF(C$250>$B$136,IF($B$137>=C$250,B252+$B$140,0),0))   <- as written in C252  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=265000, E=400000, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$250=$B$136,$B$138,IF(M$250>$B$136,IF($B$137>=M$250,H252+$B$140,0),0))   <- as written in M252  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$250=$B$136,$B$138,IF(AK$250>$B$136,IF($B$137>=AK$250,AI252+$B$140,0),0))   <- as written in AK252  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[253] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$250>=$B$148,IF(C$250<=$B$149,$B$150,0),0)   <- as written in C253  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=400000, G=400000, H=400000, M=400000, N=400000, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[254] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$250>=$B$155,IF(C$250<=$B$156,$B$157,0),0)   <- as written in C254  fmt [$$]#,##0
        values: C=0, D=60000, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[255] A="Total fixed costs"
    B:H,M:AK  =SUM(B252:B254)   <- as written in B255  fmt [$$]#,##0
        values: B=0, C=130000, D=325000, E=400000, F=400000, G=400000, H=400000, M=400000, N=400000, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[256] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$250=$B$167,$B$170,IF(C$250>$B$167,IF($B$169>=C$250,B256+$B$174,0),0))   <- as written in C256  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$250=$B$167,$B$170,IF(M$250>$B$167,IF($B$169>=M$250,H256+$B$174,0),0))   <- as written in M256  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$250=$B$167,$B$170,IF(AK$250>$B$167,IF($B$169>=AK$250,AI256+$B$174,0),0))   <- as written in AK256  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[257] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$250>=$B$180,IF(C$250<=$B$181,$B$183,0),0)   <- as written in C257  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[258] A="Total Variable costs"
    B:H,M:AK  =SUM(B256:B257)   <- as written in B258  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[259] A="Total costs"
    B:H,M:AK  =B255+B258   <- as written in B259  fmt [$$]#,##0
        values: B=0, C=130000, D=325000, E=400000, F=400000, G=400000, H=400000, M=400000, N=400000, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[260] A="Total costs (if successful) discounted"
    B  =B255 + B258   <- as written in B260  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C255*(1-$B$134)^(C$250-1) + C258*(1-$B$164)^(C$250-1)   <- as written in C260  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=312000, E=368640, F=353894.4, G=339738.624, H=326149.079, M=313103.1159, N=300578.9912, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK255/$B$134*(1-$B$134)^(AK$250-1) + AK258/$B$134*(1-$B$164)^(AK$250-1)   <- as written in AK260  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[261] A="NPV total costs, if charity successful"
    B  =SUM(B260:AK260)   <- as written in B261  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=2444104.21
    C  =IF(ROUND(B261,0)=ROUND(B193,0),"$","ERROR please check formulas are corect")   <- as written in C261  (pattern 2 of 2 in this row)
        values: C=$
[263] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B250>$B$114,0,B255)   <- as written in B263  fmt [$$]#,##0
        values: B=0, C=130000, D=325000, E=400000, F=400000, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[264] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$250>$B$114,0,$B$115*B258)   <- as written in B264  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[265] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B263:B264)   <- as written in B265  fmt [$$]#,##0
        values: B=0, C=130000, D=325000, E=400000, F=400000, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[266] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B263*(1-$B$134)^(B$250-1) + B264*(1-$B$164)^(B$250-1)   <- as written in B266  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=130000, D=312000, E=368640, F=353894.4, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK263/$B$134*(1-$B$134)^(AK$250-1) + AK264/$B$164*(1-$B$164)^(AK$250-1)   <- as written in AK266  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[267] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B266:AK266)   <- as written in B267  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=1164534.4
    C  =IF(ROUND(B267,0)=ROUND(B194,0),"$","ERROR please check formulas are corect")   <- as written in C267  (pattern 2 of 2 in this row)
        values: C=$
[269] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$250=$B$167,$B$171,IF(C$250>$B$167,IF($B$169>=C$250,B269+$B$175,0),0))   <- as written in C269  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=598.1075579, D=1196.215116, E=1794.322674, F=2392.430232, G=2990.537789, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$250=$B$167,$B$171,IF(M$250>$B$167,IF($B$169>=M$250,H269+$B$175,0),0))   <- as written in M269  (pattern 2 of 2 in this row)
        values: M=0
    I:L  EMPTY (no value, no formula)
[270] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$250>=$B$180,IF(C$250<=$B$181,$B$184,0),0)   <- as written in C270
        values: C=0, D=0, E=0, F=0, G=0, H=2990.537789, M=2990.537789, N=2990.537789, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[271] A="Total impact"
    B:H,M:AK  =SUM(B269:B270)   <- as written in B271
        values: B=0, C=598.1075579, D=1196.215116, E=1794.322674, F=2392.430232, G=2990.537789, H=2990.537789, M=2990.537789, N=2990.537789, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[272] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C271*(1-$B$165)^(C$250-1)   <- as written in C272  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=598.1075579, D=1179.468104, E=1744.433326, F=2293.348346, G=2826.551836, H=2786.980111, M=2747.962389, N=2709.490916, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK271/$B$165*(1-$B$165)^(AK$250-1)   <- as written in AK272  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[273] A="Total impact, NPV"
    B  =SUM(B272:AK272)   <- as written in B273  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16886.34259
    C  =IF(ROUND(B273,0)=ROUND(B199,0),$B$5,"ERROR please check formulas are corect")   <- as written in C273  (pattern 2 of 2 in this row)
        values: C=DALYs
[276] A="Result 3 – cost effectiveness, assume sucess"
[277] A="R3: Total cost, assume success" | C="$"
    B  =B$261   <- as written in B277  fmt [$$]#,##0
        values: B=2444104.21
[278] A="R3: Total impact, assume success"
    B  =B$273   <- as written in B278  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16886.34259
    C  =$B$5   <- as written in C278  (pattern 2 of 2 in this row)
        values: C=DALYs
[279] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =B278/(B277/1000)   <- as written in B279  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6.909010883
    C  =$B$5&"/$1000"   <- as written in C279  (pattern 2 of 2 in this row)
        values: C=DALYs/$1000
[280] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B277/B278   <- as written in B280  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=144.7385186
    C  ="$/"&$B$5   <- as written in C280  (pattern 2 of 2 in this row)
        values: C=$/DALYs
[283] A="** Result 4 – cost effectiveness FINAL RESULT **"
[284] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$261+((1-B$113)/B$113)*B$267   <- as written in B284  fmt [$$]#,##0
        values: B=2444104.21
[285] A="R4: Total impact"
    B  =B$273   <- as written in B285  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16886.34259
    C  =$B$5   <- as written in C285  (pattern 2 of 2 in this row)
        values: C=DALYs
[286] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B285/(B284/1000)   <- as written in B286  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6.909010883
    C  =$B$5&"/$1000"   <- as written in C286  (pattern 2 of 2 in this row)
        values: C=DALYs/$1000
[287] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B284/B285   <- as written in B287  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=144.7385186
    C  ="$/"&$B$5   <- as written in C287  (pattern 2 of 2 in this row)
        values: C=$/DALYs
```
