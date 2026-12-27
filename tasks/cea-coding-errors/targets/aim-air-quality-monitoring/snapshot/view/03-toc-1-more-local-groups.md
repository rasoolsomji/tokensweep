# ToC #1 More local groups

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
[2] A="Description of intervention"
[3] A="Here, we model the effect of this charity helping more local groups in LMICs get funded and start working on setting up AQ monitoring infrastructure (+ advocacy)." | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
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
        values: K=79807.78258
    L  =(I11+J11)/2   <- as written in L11  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=130000
    E:H  EMPTY (no value, no formula)
[12] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$/year" | D="Making this a bit smaller than the default. It's a big guess but my sense is that this charity won't need a massive fixed budget."
    B,I  entered values: B=200000, I=120000  fmt [$$]#,##0
    J  =IF(I12="","", B12+(B12-I12))   <- as written in J12  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=280000
    K  =IF(($J12-$I12)=0,B12, NORMINV(rand(), AVERAGE($B12,(I12+J12)/2), (($J12-$I12)/(1.96*2))))   <- as written in K12  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=178495.2601
    L  =(I12+J12)/2   <- as written in L12  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=200000
    E:H  EMPTY (no value, no formula)
[13] A="Total additional upfront fixed costs before reaching scale [Normally: $0]" | C="$/year" | D="guess. $50,000 to develop bootcamp training materials and course structure and $10,000 on outreach / recruitment"
    B,I  entered values: B=60000, I=0  fmt [$$]#,##0
    J  =IF(I13="","", B13+(B13-I13))   <- as written in J13  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=120000
    K  =IF(($J13-$I13)=0,B13, NORMINV(rand(), AVERAGE($B13,(I13+J13)/2), (($J13-$I13)/(1.96*2))))   <- as written in K13  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=26265.80379
    L  =(I13+J13)/2   <- as written in L13  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=60000
    E:H  EMPTY (no value, no formula)
[15] A="Training staff costs"
[16] A="Bootcamp/training staff annual salary" | C="$/staff member"
    B  entered values: B=50000  fmt [$$]#,##0
    J  =IF(I16="","", B16+(B16-I16))   <- as written in J16  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J16-$I16)=0,B16, NORMINV(rand(), AVERAGE($B16,(I16+J16)/2), (($J16-$I16)/(1.96*2))))   <- as written in K16  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=50000
    L  =(I16+J16)/2   <- as written in L16  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
    D:I  EMPTY (no value, no formula)
[17] A="Number of training staff"
    B  entered values: B=4  fmt #,##0
    J  =IF(I17="","", B17+(B17-I17))   <- as written in J17  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J17-$I17)=0,B17, NORMINV(rand(), AVERAGE($B17,(I17+J17)/2), (($J17-$I17)/(1.96*2))))   <- as written in K17  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=4
    L  =(I17+J17)/2   <- as written in L17  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
    C:I  EMPTY (no value, no formula)
[18] A="Total fixed cost for additional staff" | C="$/year"
    B  =B16*B17   <- as written in B18  fmt [$$]#,##0
        values: B=200000
[20] A="2. VARIABLE CHARITY COSTS" | D="We are highly uncertain about if and what variable costs may be needed, so we set them to 0. We think that, if there are additional expenses, they could be covered from the assumed fixed costs."
[21] A="Variable charity cost per year" | C="$/local team/year"
    B  entered values: B=0  fmt [$$]#,##0
[22] A="Total charity varible costs per person reached" | C="$/local team/year"
    B  =B21/B98   <- as written in B22  (pattern 1 of 3 in this row)  fmt [$$]#,##0.000
        values: B=0
    K  =K16+IF(#REF!="",0,K17/#REF!)   <- as written in K22  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=#REF!
    L  =(I22+J22)/2   <- as written in L22  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[25] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[26] A="Total fixed costs in year 1" | C="$/year"
    B  =B11   <- as written in B26  fmt [$$]#,##0
        values: B=130000
[27] A="Total fixed costs when at scale" | C="$/year"
    B  =B12+B18   <- as written in B27  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=400000
    K  =K12   <- as written in K27  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=178495.2601
    L  =(I27+J27)/2   <- as written in L27  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[28] C="$/person/year"
    A  ="Total variable cost per "&$B$4   <- as written in A28  (pattern 1 of 3 in this row)
        values: A=Total variable cost per person
    B,K  =B22   <- as written in B28  (pattern 2 of 3 in this row)  fmt [$$]#,##0.000
        values: B=0, K=#REF!
    L  =(I28+J28)/2   <- as written in L28  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[31]
    A  ="Effects per "&$B$4   <- as written in A31
        values: A=Effects per person
[32] A="Key assumptions / data"
[33] A="One year of doubled consumption to DALYs [fixed]" | C="ratio"
    B  =1/2.5   <- as written in B33  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.4
    I  entered values: I=0.1  fmt #,##0.000
    J  =IF(I33="","", B33+(B33-I33))   <- as written in J33  (pattern 2 of 4 in this row)  fmt #,##0.000
        values: J=0.7
    K  =IF(($J33-$I33)=0,B33, NORMINV(rand(), AVERAGE($B33,(I33+J33)/2), (($J33-$I33)/(1.96*2))))   <- as written in K33  (pattern 3 of 4 in this row)  fmt 0.000
        values: K=0.2147907089
    L  =(I33+J33)/2   <- as written in L33  (pattern 4 of 4 in this row)
        values: L=0.4
    D:H  EMPTY (no value, no formula)
[34] A="Discount rate for impacts [1.4% for health, 4% for icome/other]" | C="% discounted"
    B,I  entered values: B=0.014, I=0.01  fmt 0.0%
    J  =IF(I34="","", B34+(B34-I34))   <- as written in J34  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.018
    K  =IF(($J34-$I34)=0,B34, NORMINV(rand(), AVERAGE($B34,(I34+J34)/2), (($J34-$I34)/(1.96*2))))   <- as written in K34  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.01570092216
    L  =(I34+J34)/2   <- as written in L34  (pattern 3 of 3 in this row)
        values: L=0.014
    D:H  EMPTY (no value, no formula)
[36] A="Health effect of the intervention (ToC #1)"
[37] A="Expected PM2.5 decrease due to improved AQ monitoring"
[38] A="Average baseline PM2.5 in urban areas globally" | C="µg / m3" | D="2019 urban annual global average" | E="https://data.who.int/indicators/i/87345F3/F810947"
    B  entered values: B=32.9  fmt #,##0.0
[39] A="Adjustment for promising target cities" | C="% multiplier" | D="target cities will have higher PM2.5 than non target cities"
    B  entered values: B=0.2  fmt 0%
[40] A="Estimated average baseline PM2.5 in target cities" | C="µg / m3"
    B  =B38*(1+B39)   <- as written in B40  fmt #,##0.00
        values: B=39.48
[41] A="Expected reduction in PM2.5 due to monitoring if successful" | C="µg / m3" | D="Note that the paper has a range of estimates based on modeling choices. Some are much larger than this. We're leaning conservative. Update: Andrea La Nauze confirmed via email that the "-3.9 µg/m^3" figure is a cumulative, per year reduction post monitor installation. That means that treating it as a one-off reduction (as we are doing) is very likely underestimating the effect." | E="(Jha and La Nauze, 2022) Table S2"
    B  entered values: B=3.9  fmt #,##0.0
[42] A="Internal validity adjustment" | C="% multiplier" | D="subjective guess"
    B  entered values: B=0.7  fmt 0%
[43] A="External validity adjustment" | C="% multiplier" | D="subjective guess"
    B  entered values: B=0.85  fmt 0%
[44] A="Discounted effect size" | C="µg / m3"
    B  =B41*B42*B43   <- as written in B44  fmt #,##0.00
        values: B=2.3205
[45] A="% chance of each local team that receives EPIC funding successfully triggers PM2.5 reductions" | C="%" | D="assumption that teams successfully carry out AQ monitoring and advocacy activities that result in decreases in PM2.5"
    B  entered values: B=0.2  fmt 0%
    J  =IF(I45="","", B45+(B45-I45))   <- as written in J45  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J45-$I45)=0,B45, NORMINV(rand(), AVERAGE($B45,(I45+J45)/2), (($J45-$I45)/(1.96*2))))   <- as written in K45  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.2
    L  =(I45+J45)/2   <- as written in L45  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[46] A="Average expected treatment effect on PM2.5 reduction" | C="µg / m3" | D="this requires assumption of linear relationship between PM2.5 and DALY burden to hold. but simplifies calculations - in reality X% may achieve full 10ug/m3 reduction and other teas may achiev 0% reduction"
    B  =B44*B45   <- as written in B46  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: B=0.4641
    J  =IF(I46="","", B46+(B46-I46))   <- as written in J46  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J46-$I46)=0,B46, NORMINV(rand(), AVERAGE($B46,(I46+J46)/2), (($J46-$I46)/(1.96*2))))   <- as written in K46  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=0.4641
    L  =(I46+J46)/2   <- as written in L46  (pattern 4 of 4 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[47] A="Estimated average expected reduction in PM2.5" | C="% reduction"
    B  =B46/B40   <- as written in B47  fmt 0.0%
        values: B=0.01175531915
[48] A="Estimated DALYs attributable to PM2.5"
[49] A="Total DALYs attributable to PM2.5 globally (2021)" | C="DALYs/year" | D="2021 GBD data" | E="https://vizhub.healthdata.org/gbd-results/"
    B  entered values: B=120004672  fmt #,##0
[50] A="Global population (2021)" | C="people" | D="2021 our world in data estimate" | E="https://ourworldindata.org/grapher/population?time=1960..latest"
    B  entered values: B=7950000000  fmt #,##0
[51] A="Average DALYs per person attributable to PM2.5 (globally)" | C="DALY/person/year"
    B  =B49/B50   <- as written in B51  fmt #,##0.000
        values: B=0.0150949273
[52] A="Adjustment for burden in likely target cities" | C="% multiplier" | D="A guess. Could be improved"
    B  entered values: B=0.3  fmt 0%
[53] A="Estimated average DALYs per person attributable to PM2.5 in potential target cities" | C="DALY/person/year"
    B  =B51*(1+B52)   <- as written in B53  fmt #,##0.000
        values: B=0.01962340549
[54] A="Expected DALY reduction due to decreased PM2.5"
[55] A="Estimated DALY burden reduction due to reduced PM2.5 per person" | C="DALYs/person/year" | D="Note that, for simplicity, we are assuming a linear relationship between the reduction in PM2.5 and reduction in mortality"
    B  =B47*B53   <- as written in B55  (pattern 1 of 4 in this row)  fmt #,##0.0000
        values: B=0.0002306793943
    J  =IF(I55="","", B55+(B55-I55))   <- as written in J55  (pattern 2 of 4 in this row)  fmt 0%
        values: J=
    K  =IF(($J55-$I55)=0,B55, NORMINV(rand(), AVERAGE($B55,(I55+J55)/2), (($J55-$I55)/(1.96*2))))   <- as written in K55  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.0002306793943
    L  =(I55+J55)/2   <- as written in L55  (pattern 4 of 4 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[56] A="Attribution of effect to charity"
[57] A="% of effect size attributable to charity" | C="%" | D="Very subjective input. One view is that only a minority of the effect should be attributed to the charity (as opposed to e.g. the delivering team itself). On the other hand, we are already only taking credit for 2 years of impact (see line 58), so we believe that setting this at less than 100% would amount to double-discounting."
    B  entered values: B=1  fmt 0%
[58] A="Interim effect size"
[59] A="Estimated DALY burden reduction attributable to charity" | C="DALYs/year"
    B  =B55*B57   <- as written in B59  fmt #,##0.00000
        values: B=0.0002306793943
[60] A="Timing of effect"
[61] A="Number of years that impact spread over" [note] | C="years" | D="A guess. Interpretation = years of counterfactual speed-up. We assume that, without this charity's work, the group would get funded anyway ~2 years later. Hence, we only take credit for two years of the effect."
    B  entered values: B=2
    J  =IF(I61="","", B61+(B61-I61))   <- as written in J61  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J61-$I61)=0,B61, NORMINV(rand(), AVERAGE($B61,(I61+J61)/2), (($J61-$I61)/(1.96*2))))   <- as written in K61  (pattern 2 of 3 in this row)
        values: K=2
    L  =(I61+J61)/2   <- as written in L61  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[62] A="Years before the monitoring --> action" | C="years" | D="Jha and La Nauze detects change since year 2 which is rather surprising. In Uganda case, it took 5 years since the birth of AirQo til air quality mentioned in Uganda National Development Plan and another four years for standards to be enacted. We assume that, with support, these periods will shorten."
    B  entered values: B=6
[63] A="Years from action --> health benefit" | C="years" | D="Most health-related DALYs due to PM2.5 are delayed/chronic - though there is also a big contribution to under-5 mortality. Guessing 10 years on average, but very uncertain."
    B  entered values: B=10
[64] A="Delay on impact starting from intervention date [Suggest: 0]"
    B  =B62+B63   <- as written in B64  (pattern 1 of 4 in this row)
        values: B=16
    J  =IF(I64="","", B64+(B64-I64))   <- as written in J64  (pattern 2 of 4 in this row)
        values: J=
    K  =IF(($J64-$I64)=0,B64, NORMINV(rand(), AVERAGE($B64,(I64+J64)/2), (($J64-$I64)/(1.96*2))))   <- as written in K64  (pattern 3 of 4 in this row)
        values: K=16
    L  =(I64+J64)/2   <- as written in L64  (pattern 4 of 4 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[65] C="DALYs per person"
    A  ="Value of impact in year of intervention (discounted), per "&$B$4   <- as written in A65  (pattern 1 of 4 in this row)
        values: A=Value of impact in year of intervention …
    B  =IF(B61="ongoing", B59/B$34, B59*((1-(1-B$34)^B61))/(B$34)) *(1-B$34)^(B64)   <- as written in B65  (pattern 2 of 4 in this row)  fmt #,##0.00000
        values: B=0.0003656105217
    K  =IF(K61="ongoing", #REF!/K$34, #REF!*((1-(1-K$34)^K61))/(K$34)) *(1-K$34)^(K64)   <- as written in K65  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I65+J65)/2   <- as written in L65  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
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
[79] C="DALYs/person/year" | D="unlikely any harms from this itnervention"
    A  ="Health disbenefits per "&$B$4&" per year"   <- as written in A79  (pattern 1 of 2 in this row)
        values: A=Health disbenefits per person per year
    B  entered values: B=0  fmt #,##0.00
    L  =(I79+J79)/2   <- as written in L79  (pattern 2 of 2 in this row)
        values: L=0
    E:K  EMPTY (no value, no formula)
[80] A="Cost per beneficiary per year [Optional, delete if a DALY/$ CEA]" [note] | C="$/person/year"
    B  entered values: B=0  fmt [$$]#,##0.00
    L  =(I80+J80)/2   <- as written in L80
        values: L=0
[82] A="Total impact per person per year"
[83] A="Total net impact per person per year" | C="DALYs/person/year"
    B  =B65-B79   <- as written in B83  (pattern 1 of 3 in this row)  fmt #,##0.00000
        values: B=0.0003656105217
    K  =K65+#REF!-K79   <- as written in K83  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I83+J83)/2   <- as written in L83  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[86] A="Reach of intervention"
[88]
    A  ="Number of "&$B$4&"s can reach a year when at scale"   <- as written in A88
        values: A=Number of persons can reach a year when …
[89] A="[Subheading]"
[90] A="Number of high-quality teams that get rejected by EPIC due to lack of knowledge, per year" | C="local groups" | D="Last year, had 31 awardees out of 60 "competitive" applications" | E="Christa Hasenkopf interview"
    B  =60-31   <- as written in B90
        values: B=29
[91] A="Percentage of these that will take part in the bootcamp" | C="%" | D="A guess"
    B  entered values: B=0.65  fmt 0%
[92] A="Percentage of bootcamp graduate who will get funded" | C="%" | D="A guess"
    B  entered values: B=0.65  fmt 0%
[93] A="Number of additional local teams receiving funding from EPIC due to training per year" | C="local teams/year"
    B  =B90*B91*B92   <- as written in B93  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=12.2525
    J  =IF(I93="","", B93+(B93-I93))   <- as written in J93  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J93-$I93)=0,B93, NORMINV(rand(), AVERAGE($B93,(I93+J93)/2), (($J93-$I93)/(1.96*2))))   <- as written in K93  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=12.2525
    L  =(I93+J93)/2   <- as written in L93  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[94] A="Size of population represented by each local group" | C="people" | D="We assume that each local group will be able to represent and affect the population of a city. (Note that this may be an underestimate - EPIC aims for country-level effects.) We generate this estimate by calculating the geometric average of the populations of the largest cities in the top 20 countries in our geographic assessment."
    B  =Cities!C24   <- as written in B94  fmt #,##0
        values: B=1613307.549
[95] A="Total population reached by additional local teams havnig funding" | C="people/year"
    B  =B93*B94   <- as written in B95  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=19767050.74
    K  =K93*#REF!   <- as written in K95  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I95+J95)/2   <- as written in L95  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[97]
    A  ="Total number of "&$B$4&"s can reach a year when at scale"   <- as written in A97
        values: A=Total number of persons can reach a year…
[98] A="Number of people reached per year, at scale" | C="people/year"
    B,K  =B95   <- as written in B98  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=19767050.74, K=#REF!
    L  =(I98+J98)/2   <- as written in L98  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[101] A="Interim Result 1 – cost effectiveness, at scale, assume success, ignoring counterfactuals"
[102] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$27+B$28*B103   <- as written in B102  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=400000, K=#REF!
    L  =(I102+J102)/2   <- as written in L102  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[103] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B,K  =B98   <- as written in B103  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=19767050.74, K=#REF!
    C  =$B$4&"s/year"""   <- as written in C103  (pattern 2 of 3 in this row)
        values: C=persons/year"
    L  =(I103+J103)/2   <- as written in L103  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[104] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B,K  =B$83*B103   <- as written in B104  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7227.041733, K=#REF!
    C  =$B$5&"/year"   <- as written in C104  (pattern 2 of 3 in this row)
        values: C=DALYs/year
    L  =(I104+J104)/2   <- as written in L104  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[105] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B104/(B102/1000)   <- as written in B105  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=18.06760433, K=#REF!
    C  =$B$5&"/$1000"   <- as written in C105  (pattern 2 of 3 in this row)
        values: C=DALYs/$1000
    L  =(I105+J105)/2   <- as written in L105  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[106] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B102/B104   <- as written in B106  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=55.34768094
    C  ="$/"&$B$5   <- as written in C106  (pattern 2 of 2 in this row)
        values: C=$/DALYs
[110] A="Tractability & counterfactuals"
[111] A="Probability of success etc"
[112] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%" | D="charity actions itself are direct delivery of training etc, tractability of local teams influencing the desired outcomes are already accounted for in effects section"
    B  entered values: B=1  fmt 0%
[113] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=4
[114] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0.4  fmt 0%
[115] A="Counterfactuals due to change happening anyway"
[116] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted" | D="Setting this as 0 because we're already modeling the years of counterfactual speedup."
    B  entered values: B=0  fmt 0%
[117] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B116)),"never")   <- as written in B117  fmt 0.0
        values: B=never
[118] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B113&"yrs"   <- as written in A118  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B116)^B113   <- as written in B118  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0
[119] C="%"
    A  =" In case useful: Total prob. change happens within "&B113&"yrs"   <- as written in A119  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B112)*(1-B116)^B113   <- as written in B119  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=1
[121] A="Interim Result 2 – cost effectiveness, at scale"
[122] A="R2: Cost effectiveness per year, at scale (Impact/$1000)" | C="DALYs/$1000"
    B  =1000*(1/B123)   <- as written in B122  fmt #,##0.0
        values: B=18.06760433
[123] C="$/DALY"
    A  ="R2: Cost effectiveness per year, at scale in year "&B113&" ($/Impact)"   <- as written in A123  (pattern 1 of 2 in this row)
        values: A=R2: Cost effectiveness per year, at scal…
    B  =B$106*1/(B$112*(1-B$118))   <- as written in B123  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: B=55.34768094
[127] A="Timing to scale and discounting"
[128] A="This section provide a check on the timeline below. The timeline is easier to read and understand and should give the same result. As such, we keep some of the calcualtions here hidden."
[130] A="Timing for fixed costs"
[131] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
    B  entered values: B=0.04  fmt 0.0%
[132] A="Period [1] – scaling costs"
[133] A="Cost period begins in year __ [fixed]" | C="Year"
    B  entered values: B=1  fmt #,##0
[134] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
    B  entered values: B=3  fmt #,##0
[135] A="Costs at period start" | C="$" | E="-"
    B  =B$26   <- as written in B135  fmt [$$]#,##0
        values: B=130000
[136] A="Costs at period end" | C="$"
    B  =B$27   <- as written in B136  fmt [$$]#,##0
        values: B=400000
[137] A="Step1: Increase per year" | C="$"
    B  =(B136-B135)/(B134-B133)   <- as written in B137  fmt [$$]#,##0
        values: B=135000
[138] A="Step2: Total length of period" | C="years"
    B  =B134-B133+1   <- as written in B138  fmt #,##0.00
        values: B=3
[139] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$131)^B138   <- as written in B139  fmt 0.00%
        values: B=0.884736
[140] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B135*((1-B139)) + B137*((1-B139)/(B$131)-1-(B138-1)*B139)) /(B$131))   <- as written in B140  fmt [$$]#,##0
        values: B=753040
[141] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B140*(1-B$131)^(B133-1)   <- as written in B141  fmt [$$]#,##0
        values: B=753040
[142] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B135*((1-(1-B$131)^(B134-B133+1))) + ((B136-B135)/(B134-B133))*((1-(1-B$131)^(B134-B133+1))/(B$131)-1-((B134-B133+1)-1)*(1-B$131)^(B134-B133+1))) /(B$131)) *(1-B$131)^(B133-1)   <- as written in B142  fmt [$$]#,##0
        values: B=753040
[143] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$113<B133,0, IF(B$113>B134,B142, ((B135*((1-(1-B$131)^(B$113-B133+1))) + B137*((1-(1-B$131)^(B$113-B133+1))/(B$131)-1-((B$113-B133+1)-1)*(1-B$131)^(B$113-B133+1))) /(B$131)) *(1-B$131)^(B133-1) ))   <- as written in B143  fmt [$$]#,##0
        values: B=753040
[144] A="Period [2] – ongoing costs"
[145] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
    B  =B$134+1   <- as written in B145  fmt #,##0
        values: B=4
[146] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year" | D="Modelling charity as existing for 8 years only if successful as long term impacts highly uncertain"
    B  entered values: B=8
[147] A="Costs each year over period are" | C="$/year"
    B  =B$27   <- as written in B147  fmt [$$]#,##0
        values: B=400000
[148] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B146="ongoing", B147/B$131, B147*((1-(1-B$131)^B146))/(B$131)) - B147*((1-(1-B$131)^(B145-1)))/(B$131))   <- as written in B148  fmt [$$]#,##0
        values: B=1633464.21
[149] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$113<B145,0,IF(B$113>=B146,B148, ( B147*((1-(1-B$131)^B$113))/(B$131) - B147*((1-(1-B$131)^(B145-1)))/(B$131) )))   <- as written in B149  fmt [$$]#,##0
        values: B=353894.4
[151] A="Fixed costs: Other – one off costs"
    B  =IF(B$13=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B151  fmt #,##0
        values: B=
[152] A="Costs are spread out starting in year __" | C="Year"
    B  entered values: B=2
[153] A="Costs are spread out ending in year __" | C="Year"
    B  entered values: B=2
[154] A="Costs each year over period are"
    B  =B$13/(B153-B152+1)   <- as written in B154  fmt [$$]#,##0
        values: B=60000
[155] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B153="ongoing", B154/B$131, B154*((1-(1-B$131)^B153))/(B$131)) - B154*((1-(1-B$131)^(B152-1)))/(B$131))   <- as written in B155  fmt [$$]#,##0
        values: B=57600
[156] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$113<B152,0,IF(B$113>=B153,B155, ( #REF!*((1-(1-B$131)^B$113))/(B$131) - #REF!*((1-(1-B$131)^(B152-1)))/(B$131) )))   <- as written in B156  fmt [$$]#,##0
        values: B=57600
[158] A="Timing for impacts and variable costs"
[159] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%"
[160] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%"
[161] A="Effective discount rate, for costs over time" [note]
    B  =B$131   <- as written in B161  fmt 0.0%
        values: B=0.04
[162] A="Effective discount rate, for impacts over time"
    B  =B$34+B$116-(B159+B160)   <- as written in B162  fmt 0.0%
        values: B=0.014
[163] A="Period [1] – initial scaling [scale increases each year]"
[164] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
    B  entered values: B=0  fmt #,##0
[165] A="Number of people reached in first year of period 1 [suggest: 0]" [note] | C="People"
    B  entered values: B=0  fmt #,##0
[166] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
    B  entered values: B=5  fmt #,##0
[167] A="Cost in first year of period"
    B  =B165*$B$22   <- as written in B167  fmt [$$]#,##0
        values: B=0
[168] A="Impact in frist year of period"
    B  =B165*B$83   <- as written in B168  fmt #,##0
        values: B=0
[169]
    A  ="Additional "&$B$4&"s reached per year when at scale"   <- as written in A169  (pattern 1 of 3 in this row)
        values: A=Additional persons reached per year when…
    B  =B$98   <- as written in B169  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=19767050.74
    C  =$B$4&"/year"   <- as written in C169  (pattern 3 of 3 in this row)
        values: C=person/year
[170]
    A  ="Additional "&$B$4&"s reached each year when scaling"   <- as written in A170  (pattern 1 of 3 in this row)
        values: A=Additional persons reached each year whe…
    B  =(B169-B165)/(B166-B164)   <- as written in B170  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=3953410.148
    C  =$B$4&"/year"   <- as written in C170  (pattern 3 of 3 in this row)
        values: C=person/year
[171] A="Additional cost each year when scaling" | C="$/year"
    B  =B$28*B170   <- as written in B171  fmt [$$]#,##0
        values: B=0
[172] A="Additional impact each year when scaling"
    B  =B$83*B170   <- as written in B172  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1445.408347
    C  =$B$5&"/year"   <- as written in C172  (pattern 2 of 2 in this row)
        values: C=DALYs/year
[173] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B167*((1-(1-B$161)^(B166-B164+1))) + B171*((1-(1-B$161)^(B166-B164+1))/(B$161)-1-((B166-B164+1)-1)*(1-B$161)^(B166-B164+1))) /(B$161)) *(1-B$161)^(B164-1)   <- as written in B173  fmt [$$]#,##0
        values: B=0
[174] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B114* IF(B$113<B164,0, IF(B$113>B166,B173, ((B$28*B165*((1-(1-B$161)^(B$113-B164+1))) + B171*((1-(1-B$161)^(B$113-B164+1))/(B$161)-1-((B$113-B164+1)-1)*(1-B$161)^(B$113-B164+1))) /(B$161)) *(1-B$161)^(B164-1) ))   <- as written in B174  fmt [$$]#,##0
        values: B=0
[175] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B168*((1-(1-B$162)^(B166-B164+1))) + B172*((1-(1-B$162)^(B166-B164+1))/(B$162)-1-((B166-B164+1)-1)*(1-B$162)^(B166-B164+1))) /(B$162)) *(1-B$162)^(B164-1)   <- as written in B175  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=20884.35012
    C  =$B$5   <- as written in C175  (pattern 2 of 2 in this row)
        values: C=DALYs
[176] A="Period [2] – running at scale [scale is now constant each year]"
[177] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
    B  =B$166+1   <- as written in B177  fmt #,##0
        values: B=6
[178] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  =B$146   <- as written in B178  fmt #,##0
        values: B=8
[179] A="Annual number of people reached"
    B  =B$98   <- as written in B179  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=19767050.74
    C  =$B$4&"/year"   <- as written in C179  (pattern 2 of 2 in this row)
        values: C=person/year
[180] A="Annual cost" | C="$/year"
    B  =B$28*B179   <- as written in B180  fmt [$$]#,##0
        values: B=0
[181] A="Annual Impact"
    B  =B$83*B179   <- as written in B181  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7227.041733
    C  =$B$5&"/year"   <- as written in C181  (pattern 2 of 2 in this row)
        values: C=DALYs/year
[182] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B178="ongoing", B180/B$161, B180*((1-(1-B$161)^B178))/(B$161)) - B180*((1-(1-B$161)^(B177-1)))/(B$161))   <- as written in B182  fmt [$$]#,##0
        values: B=0
[183] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$114* IF(B$113<B177,0,IF(B$113>=B178,B182, ( B180*((1-(1-B$161)^B$113))/(B$161) - B180*((1-(1-B$161)^(B177-1)))/(B$161) ) ))   <- as written in B183  fmt [$$]#,##0
        values: B=0
[184] A="NPV of impact over period [assumes steady]"
    B  =(IF(B178="ongoing", B181/B$162, B181*((1-(1-B$162)^B178))/(B$162)) - B181*((1-(1-B$162)^(B177-1)))/(B$162))   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=19923.79584
    C  =$B$5   <- as written in C184  (pattern 2 of 2 in this row)
        values: C=DALYs
[185] A="Total vairable costs"
[186] A="Total NPV of variable costs over period"
    B  =B$173+B$182   <- as written in B186  fmt [$$]#,##0
        values: B=0
[189] A="Total discounted costs accounting for chance of success"
[190] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$142+B$155+B$148+B$173+B$182   <- as written in B190  fmt [$$]#,##0
        values: B=2444104.21
[191] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$143+B$156+B$149+B$174+B$183   <- as written in B191  fmt [$$]#,##0
        values: B=1164534.4
[192] A="Total expected cost per successful charity" | C="$"
    B  =B190+((1-B$112)/B$112)*B191   <- as written in B192  fmt [$$]#,##0
        values: B=2444104.21
[194] A="Total discounted costs and impact over time"
[195] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B192   <- as written in B195  fmt #,##0
        values: B=2444104.21
[196] A="Total impact, NPV" | C="DALYs"
    B  =B$175+B$184   <- as written in B196  fmt #,##0
        values: B=40808.14595
[200] A="[OPTIONAL] Costs/savings to governments and other charities"
[201] A="↓ Hidden by default but reveal if you want to use ↓"
[202] A="1. KEY ASSUMPTIONS" [note]
[203] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[204] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[205] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[206] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[208] A="2. NON-CHARITY COSTS" [note]
[209] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[210] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[211] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$4&" per year"   <- as written in A211
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[213] A="3. NON-CHARITY COSTS TIMING"
[214] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[215] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B209*(1-B$131)^(B214-1)   <- as written in B215  fmt [$$]#,##0
        values: B=0
[216] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[217] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B178   <- as written in B217  fmt #,##0
        values: B=8
[218] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B217="ongoing", B210/B$131, B210*((1-(1-B$131)^B217))/(B$131)) - B210*((1-(1-B$131)^(B216-1)))/(B$131))   <- as written in B218  fmt [$$]#,##0
        values: B=0
[219] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$4&" per year"   <- as written in A219
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[220] A="Total variable costs (discounted)" [note] | C="$"
    B  =B211/B$28*B$186*(1-B$161)^B219   <- as written in B220  fmt [$$]#,##0
        values: B=#DIV/0!
[221] A="Total non-charity costs"
    B  =B220+B218+B215   <- as written in B221  fmt [$$]#,##0
        values: B=#DIV/0!
[223] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[224] A="Would this money have been spent anyway?" | B="Yes/no"
[225]
    A:B  =A116   <- as written in A225  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0
[226]
    A:B  =A117   <- as written in A226
        values: A=In case useful: Number yrs until 50%+ ch…, B=never
[227] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[229] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B114/2   <- as written in B229  fmt 0%
        values: B=0.2
[230] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B229*B221   <- as written in B230  fmt [$$]#,##0
        values: B=#DIV/0!
[231] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B221+((1-B$112)/B$112)*B230   <- as written in B231  fmt [$$]#,##0
        values: B=#DIV/0!
[233] A="5. RESULTS"
[234] A="Average consumption in country/location" | C="$"
    B  =(B205*(10^9)*B206)/(B204*(10^6))   <- as written in B234  fmt [$$]#,##0
        values: B=#DIV/0!
[235] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B221*B203/(B204*(10^6))   <- as written in B235  fmt [$$]#,##0.00
        values: B=#DIV/0!
[236] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B235/B234))/ln(2)   <- as written in B236  fmt 0.00000
        values: B=#DIV/0!
[237] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B236*(B204*10^6)   <- as written in B237  fmt 0
        values: B=#DIV/0!
[238] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B237*B$33   <- as written in B238  fmt 0
        values: B=#DIV/0!
[239]
    A  =$B$5&" total cost/benefit"   <- as written in A239  (pattern 1 of 3 in this row)
        values: A=DALYs total cost/benefit
    B  =IF(C239="[DALY]",B238,IF(C239="[Consumption doublings]",B237,"please fill"))   <- as written in B239  (pattern 2 of 3 in this row)  fmt 0
        values: B=please fill
    C  =$B$5   <- as written in C239  (pattern 3 of 3 in this row)
        values: C=DALYs
[240] A="↑ Hidden by default but reveal if you want to use ↑"
[243] A="Results"
[246] A="Timeline check"
[247] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[249] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$247=$B$133,$B$135,IF(C$247>$B$133,IF($B$134>=C$247,B249+$B$137,0),0))   <- as written in C249  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=265000, E=400000, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$247=$B$133,$B$135,IF(M$247>$B$133,IF($B$134>=M$247,H249+$B$137,0),0))   <- as written in M249  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$247=$B$133,$B$135,IF(AK$247>$B$133,IF($B$134>=AK$247,AI249+$B$137,0),0))   <- as written in AK249  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[250] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$247>=$B$145,IF(C$247<=$B$146,$B$147,0),0)   <- as written in C250  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=400000, G=400000, H=400000, M=400000, N=400000, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[251] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$247>=$B$152,IF(C$247<=$B$153,$B$154,0),0)   <- as written in C251  fmt [$$]#,##0
        values: C=0, D=60000, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[252] A="Total fixed costs"
    B:H,M:AK  =SUM(B249:B251)   <- as written in B252  fmt [$$]#,##0
        values: B=0, C=130000, D=325000, E=400000, F=400000, G=400000, H=400000, M=400000, N=400000, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[253] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$247=$B$164,$B$167,IF(C$247>$B$164,IF($B$166>=C$247,B253+$B$171,0),0))   <- as written in C253  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$247=$B$164,$B$167,IF(M$247>$B$164,IF($B$166>=M$247,H253+$B$171,0),0))   <- as written in M253  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$247=$B$164,$B$167,IF(AK$247>$B$164,IF($B$166>=AK$247,AI253+$B$171,0),0))   <- as written in AK253  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[254] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$247>=$B$177,IF(C$247<=$B$178,$B$180,0),0)   <- as written in C254  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[255] A="Total Variable costs"
    B:H,M:AK  =SUM(B253:B254)   <- as written in B255  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[256] A="Total costs"
    B:H,M:AK  =B252+B255   <- as written in B256  fmt [$$]#,##0
        values: B=0, C=130000, D=325000, E=400000, F=400000, G=400000, H=400000, M=400000, N=400000, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[257] A="Total costs (if successful) discounted"
    B  =B252 + B255   <- as written in B257  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C252*(1-$B$131)^(C$247-1) + C255*(1-$B$161)^(C$247-1)   <- as written in C257  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=312000, E=368640, F=353894.4, G=339738.624, H=326149.079, M=313103.1159, N=300578.9912, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK252/$B$131*(1-$B$131)^(AK$247-1) + AK255/$B$131*(1-$B$161)^(AK$247-1)   <- as written in AK257  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[258] A="NPV total costs, if charity successful"
    B  =SUM(B257:AK257)   <- as written in B258  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=2444104.21
    C  =IF(ROUND(B258,0)=ROUND(B190,0),"$","ERROR please check formulas are corect")   <- as written in C258  (pattern 2 of 2 in this row)
        values: C=$
[260] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B247>$B$113,0,B252)   <- as written in B260  fmt [$$]#,##0
        values: B=0, C=130000, D=325000, E=400000, F=400000, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[261] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$247>$B$113,0,$B$114*B255)   <- as written in B261  fmt [$$]#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[262] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B260:B261)   <- as written in B262  fmt [$$]#,##0
        values: B=0, C=130000, D=325000, E=400000, F=400000, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[263] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B260*(1-$B$131)^(B$247-1) + B261*(1-$B$161)^(B$247-1)   <- as written in B263  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=130000, D=312000, E=368640, F=353894.4, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK260/$B$131*(1-$B$131)^(AK$247-1) + AK261/$B$161*(1-$B$161)^(AK$247-1)   <- as written in AK263  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[264] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B263:AK263)   <- as written in B264  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=1164534.4
    C  =IF(ROUND(B264,0)=ROUND(B191,0),"$","ERROR please check formulas are corect")   <- as written in C264  (pattern 2 of 2 in this row)
        values: C=$
[266] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$247=$B$164,$B$168,IF(C$247>$B$164,IF($B$166>=C$247,B266+$B$172,0),0))   <- as written in C266  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1445.408347, D=2890.816693, E=4336.22504, F=5781.633387, G=7227.041733, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$247=$B$164,$B$168,IF(M$247>$B$164,IF($B$166>=M$247,H266+$B$172,0),0))   <- as written in M266  (pattern 2 of 2 in this row)
        values: M=0
    I:L  EMPTY (no value, no formula)
[267] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$247>=$B$177,IF(C$247<=$B$178,$B$181,0),0)   <- as written in C267
        values: C=0, D=0, E=0, F=0, G=0, H=7227.041733, M=7227.041733, N=7227.041733, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[268] A="Total impact"
    B:H,M:AK  =SUM(B266:B267)   <- as written in B268
        values: B=0, C=1445.408347, D=2890.816693, E=4336.22504, F=5781.633387, G=7227.041733, H=7227.041733, M=7227.041733, N=7227.041733, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[269] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C268*(1-$B$162)^(C$247-1)   <- as written in C269  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1445.408347, D=2850.34526, E=4215.660639, F=5542.18852, G=6830.747351, H=6735.116888, M=6640.825251, N=6547.853698, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK268/$B$162*(1-$B$162)^(AK$247-1)   <- as written in AK269  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[270] A="Total impact, NPV"
    B  =SUM(B269:AK269)   <- as written in B270  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=40808.14595
    C  =IF(ROUND(B270,0)=ROUND(B196,0),$B$5,"ERROR please check formulas are corect")   <- as written in C270  (pattern 2 of 2 in this row)
        values: C=DALYs
[273] A="Result 3 – cost effectiveness, assume sucess"
[274] A="R3: Total cost, assume success" | C="$"
    B  =B$258   <- as written in B274  fmt [$$]#,##0
        values: B=2444104.21
[275] A="R3: Total impact, assume success"
    B  =B$270   <- as written in B275  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=40808.14595
    C  =$B$5   <- as written in C275  (pattern 2 of 2 in this row)
        values: C=DALYs
[276] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =B275/(B274/1000)   <- as written in B276  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16.69656547
    C  =$B$5&"/$1000"   <- as written in C276  (pattern 2 of 2 in this row)
        values: C=DALYs/$1000
[277] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B274/B275   <- as written in B277  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=59.89255706
    C  ="$/"&$B$5   <- as written in C277  (pattern 2 of 2 in this row)
        values: C=$/DALYs
[280] A="** Result 4 – cost effectiveness FINAL RESULT **"
[281] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$258+((1-B$112)/B$112)*B$264   <- as written in B281  fmt [$$]#,##0
        values: B=2444104.21
[282] A="R4: Total impact"
    B  =B$270   <- as written in B282  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=40808.14595
    C  =$B$5   <- as written in C282  (pattern 2 of 2 in this row)
        values: C=DALYs
[283] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B282/(B281/1000)   <- as written in B283  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=16.69656547
    C  =$B$5&"/$1000"   <- as written in C283  (pattern 2 of 2 in this row)
        values: C=DALYs/$1000
[284] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B281/B282   <- as written in B284  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=59.89255706
    C  ="$/"&$B$5   <- as written in C284  (pattern 2 of 2 in this row)
        values: C=$/DALYs
```
