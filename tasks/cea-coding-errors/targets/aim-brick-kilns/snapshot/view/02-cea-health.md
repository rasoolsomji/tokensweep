# CEA-Health

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
[2] A="Description of intervention"
[3] A="Training owners and operators of zigzag kilns to use them efficiently" | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
[4] A="Geographic focus:" [note] | B="IND-Uttar Pradesh" | I="0. This is very optional." [note]
[5] A="Beneficiary – this CEA models the costs effect and reach per:" [note] | B="kiln" | I="1. Add your best guess 90% confidence intervals." [note]
[6] A="Impact – this CEA models the impact in terms of:" | B="[DALY]" | I="2. Nice but not required if midpoint equals Column B." [note]
[7] A="DALY estimate" | B="our calculation" | D="The conservative calculation comes from Eil et al. (2000), who provide estimates of number of kilns in all of India and associated DALYs. However, they make some very conservative choices. First, they start with GBD estimates of deaths due to pollution and convert them to DALYs, rather than relying on GBD DALYs. But their ratio of DALYs to deaths is much lower than GBD's -- 8 versus 27. Secondly t…" | E="Eil et al 2020, calculations in sheet "DALY per kiln calculation"" | I="3. Column K should match formulas in Column B." [note]
[8] D="Our estimate for the cost-effectiveness for this intervention in this location" | I="4. Compare assumptions between spreadsheets." [note]
    A  ="Estimate: $/DALY in: " & B4   <- as written in A8  (pattern 1 of 2 in this row)
        values: A=Estimate: $/DALY in: IND-Uttar Pradesh
    B  =B313   <- as written in B8  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: B=314.558381
[10] A="Costs of intervention"
[12] A="1. FIXED COSTS"
[13] A="Fixed costs in [first] year [Suggest: $130,000]" | C="$" | D="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k"
    B,I  entered values: B=130000, I=60000  fmt [$$]#,##0
    J  =IF(I13="","", B13+(B13-I13))   <- as written in J13  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=200000
    K  =IF(($J13-$I13)=0,B13, NORMINV(rand(), AVERAGE($B13,(I13+J13)/2), (($J13-$I13)/(1.96*2))))   <- as written in K13  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=126708.5227
    L  =(I13+J13)/2   <- as written in L13  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=130000
    E:H  EMPTY (no value, no formula)
[14] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$" | D="Standard estimate (from Joey)"
    B,I  entered values: B=280000, I=120000  fmt [$$]#,##0
    J  =IF(I14="","", B14+(B14-I14))   <- as written in J14  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=440000
    K  =IF(($J14-$I14)=0,B14, NORMINV(rand(), AVERAGE($B14,(I14+J14)/2), (($J14-$I14)/(1.96*2))))   <- as written in K14  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=202072.9048
    L  =(I14+J14)/2   <- as written in L14  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=280000
    E:H  EMPTY (no value, no formula)
[15] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | C="$"
    B,I  entered values: B=0, I=0  fmt [$$]#,##0
    J  =IF(I15="","", B15+(B15-I15))   <- as written in J15  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: J=0
    K  =IF(($J15-$I15)=0,B15, NORMINV(rand(), AVERAGE($B15,(I15+J15)/2), (($J15-$I15)/(1.96*2))))   <- as written in K15  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=0
    L  =(I15+J15)/2   <- as written in L15  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: L=0
    D:H  EMPTY (no value, no formula)
[17] A="2. VARIABLE CHARITY COSTS"
[18] A="Training per kiln"
[19] D="Estimate from Brooks 2025, adjusted for country (based on salary of mechanical engineer). Includes training materials, venue costs, enginers, travel and food for participants, training sessions, staff time to provide ongoing support. Other factors that affect cost ratios include density of kilns/general transport costs" | E="https://www.science.org/doi/10.1126/science.adr7394 p.5"
    A  ="Cost of intervention per Kiln - Bangladesh"   <- as written in A19  (pattern 1 of 5 in this row)
        values: A=Cost of intervention per Kiln - Banglade…
    B  entered values: B=486  fmt [$$]#,##0
    C  ="$/Kiln"   <- as written in C19  (pattern 2 of 5 in this row)
        values: C=$/Kiln
    J  =IF(I19="","", B19+(B19-I19))   <- as written in J19  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J19-$I19)=0,B19, NORMINV(rand(), AVERAGE($B19,(I19+J19)/2), (($J19-$I19)/(1.96*2))))   <- as written in K19  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=486
    L  =(I19+J19)/2   <- as written in L19  (pattern 5 of 5 in this row)  fmt [$$]#,##0
        values: L=0
    F:I  EMPTY (no value, no formula)
[20] A="proportion of cost for engineers" | E="Guess"
    B  entered values: B=0.3  fmt 0%
[21] A="Engineer cost per kiln - Bangladesh"
    B  =B20*B19   <- as written in B21  fmt [$$]#,##0
        values: B=145.8
[22] A="non-engineer cost per kiln - Bangladesh"
    B  =B19-B21   <- as written in B22  fmt [$$]#,##0
        values: B=340.2
[23] A="multiplication factor - engineer salary" | D="Engineer costs differ across contexts, so we adjust the engineer portion of the variable costs. The factor is based on median salaries for mechanical engineers found on payscale. See tab 'Data: engineer costs" for sources for each country" | E="See tab 'Data: engineer costs" for sources for each country"
    B  =INDEX('Country data'!D:D,MATCH(B4,'Country data'!A:A,0))   <- as written in B23  fmt #,##0.00
        values: B=2.557377049
[24]
    A  ="Engineer cost per kiln:" & B4   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=Engineer cost per kiln:IND-Uttar Pradesh
    B  =B23*B21   <- as written in B24  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: B=372.8655738
[25]
    A  ="Total cost per kiln: " & B4   <- as written in A25  (pattern 1 of 2 in this row)
        values: A=Total cost per kiln: IND-Uttar Pradesh
    B  =B24+B22   <- as written in B25  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: B=713.0655738
[27] A="Discount for AIM efficiency" | D="Subjective estimate from Filip and Morgan"
    B  entered values: B=0.2  fmt 0%
[28] C="$/kiln"
    A  ="Total cost per "&$B$5   <- as written in A28  (pattern 1 of 4 in this row)
        values: A=Total cost per kiln
    B  =B25*(1-B27)   <- as written in B28  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: B=570.452459
    K  =K19+IF(#REF!="",0,#REF!/#REF!)   <- as written in K28  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=#REF!
    L  =(I28+J28)/2   <- as written in L28  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[30] A="Note: costs to government (or other charities) are captured in the section below (not here)"
[32] A="TOTAL CHARITY COSTS WHEN AT SCALE"
[33] A="Total fixed costs when at scale" | C="$"
    B,K  =B14   <- as written in B33  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=280000, K=202072.9048
    L  =(I33+J33)/2   <- as written in L33  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[34] C="$"
    A  ="Total variable cost per "&$B$5   <- as written in A34  (pattern 1 of 3 in this row)
        values: A=Total variable cost per kiln
    B,K  =B28   <- as written in B34  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: B=570.452459, K=#REF!
    L  =(I34+J34)/2   <- as written in L34  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[37]
    A  ="Effects per Kiln"   <- as written in A37
        values: A=Effects per Kiln
[38] A="Key assumptions"
[39] A="Discount rate for impacts" | C="% per year"
    B,I  entered values: B=0.014, I=0.01  fmt 0.0%
    J  =IF(I39="","", B39+(B39-I39))   <- as written in J39  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.018
    K  =IF(($J39-$I39)=0,B39, NORMINV(rand(), AVERAGE($B39,(I39+J39)/2), (($J39-$I39)/(1.96*2))))   <- as written in K39  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.01636417478
    L  =(I39+J39)/2   <- as written in L39  (pattern 3 of 3 in this row)
        values: L=0.014
    D:H  EMPTY (no value, no formula)
[41] A="DALYs per kiln"
[42] A="Estimate 1: top-down" | D="Note that, for simplicity, we only calculate one estimate, for Northern India"
[43] A="DALYs from AAP: IND-Uttar Pradesh" | C="DALYs" | D="DALYs attributable to ambient air pollution" | E="GBD, 2021"
    B  entered values: B=5603981  fmt #,##0
[44] A="DALYs from AAP: IND-Bihar" | C="DALYs" | E="GBD, 2021"
    B  entered values: B=1028352  fmt #,##0
[45] A="DALYs from AAP: IND-Haryana" | C="DALYs" | E="GBD, 2021"
    B  entered values: B=869343  fmt #,##0
[46] A="DALYs from AAP: IND-Punjab" | C="DALYs" | E="GBD, 2021"
    B  entered values: B=953977  fmt #,##0
[47] A="DALYs from AAP: IND-West Bengal" | C="DALYs" | E="GBD, 2021"
    B  entered values: B=1816109  fmt #,##0
[48] A="Total DALYs from AAP, IG plains" | C="DALYs" | D="IG plains = Indo-Gangetic plains of India."
    B  =SUM(B43:B47)   <- as written in B48  fmt #,##0
        values: B=10271762
[50] A="Percentage of AAP attributable to kilns, IG plains" | C="%" | D="Source says 8-14%, taking the lower-end estimate" | E="https://arxiv.org/html/2406.10723v1"
    B  entered values: B=0.08  fmt 0%
[51] A="Percentage of kiln pollution in the IG plains attributable to FCBTK & ZZ types" | C="%" | D="A guess. Most sources say that these predominate, with other types (clamps, Hoffmann, tunnel kilns etc.) being rare in this region" | E="https://www.ccacoalition.org/sites/default/files/resources/Fact%20sheet%20brick%20sector%20India.pdf"
    B  entered values: B=0.95  fmt 0%
[53] A="Brick kiln count (FCBTK + ZZ): Uttar Pradesh" | C="kilns" | E="https://arxiv.org/html/2412.04065"
    B  entered values: B=17335  fmt #,##0
[54] A="Brick kiln count (FCBTK + ZZ): Bihar" | C="kilns" | E="https://arxiv.org/html/2412.04065"
    B  entered values: B=6048  fmt #,##0
[55] A="Brick kiln count (FCBTK + ZZ): Haryana" | C="kilns" | E="https://arxiv.org/html/2412.04065"
    B  entered values: B=2079  fmt #,##0
[56] A="Brick kiln count (FCBTK + ZZ): Punjab" | C="kilns" | E="https://arxiv.org/html/2412.04065"
    B  entered values: B=2071  fmt #,##0
[57] A="Brick kiln count (FCBTK + ZZ): West Bengal" | C="kilns" | E="https://arxiv.org/html/2412.04065"
    B  entered values: B=3105  fmt #,##0
[58] A="Total of the above (estimate #1)" | C="kilns" | D="Estimate 1, from Patel et al. (2025), a remote-sensing study" | E="https://arxiv.org/html/2412.04065"
    B  =SUM(B52:B57)   <- as written in B58  fmt #,##0
        values: B=30638
[59] A="Total, estimate #2" | C="kilns" | D="Estimate 2, from GeoAI, another remote-sensing study" | E="https://www.undp.org/acceleratorlabs/untapped/case-studies/brick-kiln-monitoring-india"
    B  entered values: B=47000  fmt #,##0
[60] A="Number of FCBTK+ZZ kilns, IG plains, avg estimate" | C="kilns" | D="In the absence of a better data, I take a simple average of the two estimates. Note that this estimate is consistent with estimates from other sources, e.g. a report by Greentech that says that there are 140k kilns in India, out of which ~100k are clamps (which are mostly located outside of the Northern India region) https://www.greentechknowledgehub.de/sites/default/files/2023-07/Guidance%20docue…"
    B  =AVERAGE(B58,B59)   <- as written in B60  fmt #,##0
        values: B=38819
[62] A="DALYs per kiln in the IG plains" | C="DALYs/kiln/year"
    B  =B48*B50*B51/B60   <- as written in B62  fmt #,##0.00
        values: B=20.11009846
[64] A="Estimate 2: bottom-up"
[65] A="DALYs per kiln due to direct PM2.5"
[66] A="Particulate matter emission (PM2.5) reduction due to intervention" | C="kg/kiln/year" | E="Brooks"
    B  entered values: B=450
[67] A="% reduction in PM2.5" | C="%" | E="Brooks"
    B  entered values: B=0.09  fmt 0%
[68] A="PM2.5 DALY/kg" | C="DALYs/kg(PM2.5)" | E="Source"
    B  entered values: B=0.003  fmt 0.00E+00
[69] A="DALYs due to PM2.5 per kiln per year" | C="DALYs"
    B  =B66*B68/B67   <- as written in B69  fmt #,##0.00
        values: B=15
[71] A="DALYs per kiln due to SO2"
[72] A="SO2 emission reduction - estimate 1" | C="kg/kiln/year" | D="See fig 3 at bottom, similar SO2 as PM2.5 emissions" | E="Source"
    B  entered values: B=450
[73] A="Total bricks produced per kiln" | C="bricks/year" | D="Table S24" | E="Brooks"
    B  =61.52*100000   <- as written in B73  fmt #,##0
        values: B=6152000
[74] A="Weight of a brick" | C="kg" | D="Multiple sources agree" | E="Google"
    B  entered values: B=3  fmt #,##0.00
[75] A="Grams of SO2 per kg of brick" | C="g/kg" | D="Table 4. Average of FCBTK and two different types of ZZ kilns." | E="https://www.sciencedirect.com/science/article/pii/S1352231014006888"
    B  =AVERAGE(0.52,0.06,0.24)   <- as written in B75  fmt #,##0.00
        values: B=0.2733333333
[76] A="Relative reduction in SO2" | D="Assuming that SO2 reduction is proportional to the reduction in coal use" | E="Brooks"
    B  entered values: B=0.115  fmt 0.00%
[77] A="SO2 emission reduction - estimate 2" | C="kg/kiln/year"
    B  =B73*B74*B75/1000*B76   <- as written in B77  fmt #,##0
        values: B=580.1336
[78] A="SO2 emission reduction - average" | C="kg/kiln/year"
    B  =AVERAGE(B72,B77)   <- as written in B78  fmt #,##0
        values: B=515.0668
[79] A="SO2 DALY/kg" | C="DALYs/kg(SO2)" | E="Source"
    B  entered values: B=0.0009  fmt 0.00E+00
[80] A="DALYs due to SO2 per kiln per year" | C="DALYs"
    B  =B78*B79/B76   <- as written in B80  fmt #,##0.00
        values: B=4.030957565
[82] A="DALYs per kiln - total" | C="DALYs/kiln/year"
    B  =B69+B80   <- as written in B82  fmt #,##0.00
        values: B=19.03095757
[84] A="Final estimate"
[85] A="Average of estimates 1 and 2" | C="DALY/kiln/year"
    B  =AVERAGE(B62,B82)   <- as written in B85  fmt #,##0.00
        values: B=19.57052801
[87] A="Calculating discount for seasonality" | D="We are concerned that the studies that attribute a % of ambient air pollution to brick kilns report numbers observed during the period that brick kilns are active, i.e. the 6 dry months of winter. If that's correct, then these studies overestimate the total contribution of kilns to PM2.5 over the whole year. Here, we calculate an adjustment factor to correct for that. It is based on the fact that …"
[88] A="Summer/winter pollution ratio - Delhi" | C="ratio" | E="https://smartairfilters.com/en/blog/india-winter-more-polluted-summer-pm25/"
    B  =196/71   <- as written in B88  fmt #,##0.00
        values: B=2.76056338
[89] A="Summer/winter pollution ratio - Kolkata" | C="ratio" | E="https://smartairfilters.com/en/blog/india-winter-more-polluted-summer-pm25/"
    B  =139/44   <- as written in B89  fmt #,##0.00
        values: B=3.159090909
[90] A="Summer/winter pollution ratio - Mumbai" | C="ratio" | E="https://smartairfilters.com/en/blog/india-winter-more-polluted-summer-pm25/"
    B  =91/38   <- as written in B90  fmt #,##0.00
        values: B=2.394736842
[91] A="Summer/winter pollution ratio - Chennai" | C="ratio" | E="https://smartairfilters.com/en/blog/india-winter-more-polluted-summer-pm25/"
    B  =46/23   <- as written in B91  fmt #,##0.00
        values: B=2
[92] A="Summer/winter pollution ratio - Hyderabad" | C="ratio" | E="https://smartairfilters.com/en/blog/india-winter-more-polluted-summer-pm25/"
    B  =74/48   <- as written in B92  fmt #,##0.00
        values: B=1.541666667
[93] A="Average pollution ratio" | C="ratio"
    B  =AVERAGE(B88:B92)   <- as written in B93  fmt #,##0.00
        values: B=2.37121156
[94] A="Implied adjustment for seasonality" | C="% multiplier" | D="I.e., PM2.5 exposure during the 6 months of winter make up 70% of total annual PM2.5 exposure"
    B  =B93/(B93+1)   <- as written in B94  fmt 0%
        values: B=0.7033707371
[96] A="Final adjusted DALYs per kiln" | C="DALYs/kiln/year" | D="Note that, if our assumption about seasonality is wrong, this is likely to be an under-estimate. But it's good to lean conservative anyway, given the uncertainty in many of our inputs."
    B  =B85*B94   <- as written in B96  fmt #,##0.0
        values: B=13.76533671
[98] A="DALY reduction from increased efficiency"
[99] A="PM2.5 effect"
[100] A="DALYs caused by each kiln" | C="DALY/kiln/year" | D="Own calculation based on DALYs from Kilns (see above) and kiln estimates from various papers," | E="India: satellite paper Pakistan: satellite paper Bangladesh: satellite paper Nepal: Emissions study"
    B  =B96   <- as written in B100  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=13.76533671
    J  =IF(I100="","", B100+(B100-I100))   <- as written in J100  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J100-$I100)=0,B100, NORMINV(rand(), AVERAGE($B100,(I100+J100)/2), (($J100-$I100)/(1.96*2))))   <- as written in K100  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=13.76533671
    L  =(I100+J100)/2   <- as written in L100  (pattern 4 of 4 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[101] A="Reduction in DALYs due to intervention" | C="%" | D="ITT estimate for reduction in PM2.5 particulate matter from Bangladesh RCT. Note: 90% CI is from 4 to 14%. Given there is some complexity in calculating/measuring pollution, this is a good place to stress-test the CEA" | E="Brooks RCT p. 38 Table S13"
    B  entered values: B=0.09  fmt 0.0%
    J  =IF(I101="","", B101+(B101-I101))   <- as written in J101  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J101-$I101)=0,B101, NORMINV(rand(), AVERAGE($B101,(I101+J101)/2), (($J101-$I101)/(1.96*2))))   <- as written in K101  (pattern 2 of 3 in this row)  fmt 0.0%
        values: K=0.09
    L  =(I101+J101)/2   <- as written in L101  (pattern 3 of 3 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[102] A="reduction in effect size from rebound effect"
    B  entered values: B=-0.05  fmt 0%
[103] A="Internal validity effect" [note] | C="% change" | D="subjective"
    B  entered values: B=-0.2  fmt 0%
    J  =IF(I103="","", B103+(B103-I103))   <- as written in J103  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J103-$I103)=0,B103, NORMINV(rand(), AVERAGE($B103,(I103+J103)/2), (($J103-$I103)/(1.96*2))))   <- as written in K103  (pattern 2 of 3 in this row)  fmt 0%
        values: K=-0.2
    L  =(I103+J103)/2   <- as written in L103  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[104] A="External validity effect" [note] | C="% change" | D="subjective"
    B  entered values: B=-0.2  fmt 0%
    J  =IF(I104="","", B104+(B104-I104))   <- as written in J104  (pattern 1 of 3 in this row)  fmt 0%
        values: J=
    K  =IF(($J104-$I104)=0,B104, NORMINV(rand(), AVERAGE($B104,(I104+J104)/2), (($J104-$I104)/(1.96*2))))   <- as written in K104  (pattern 2 of 3 in this row)  fmt 0%
        values: K=-0.2
    L  =(I104+J104)/2   <- as written in L104  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[105] A="[Discounted effect size]" | C="e.g. DALYs"
    B  =B101*(1+B102)*(1+B103)*(1+B104)   <- as written in B105  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.05472
    K  =K101*(1+K103)*(1+K104)   <- as written in K105  (pattern 2 of 3 in this row)  fmt 0.0%
        values: K=0.0576
    L  =(I105+J105)/2   <- as written in L105  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[106] A="PM2.5 - interim result"
[107] C="DALY/kiln/year"
    A  ="Impact per "&$B$5&" per year"   <- as written in A107  (pattern 1 of 4 in this row)
        values: A=Impact per kiln per year
    B  =B100*B105   <- as written in B107  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: B=0.7532392249
    K  =K100   <- as written in K107  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=13.76533671
    L  =(I107+J107)/2   <- as written in L107  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[108] A="PM2.5 - timing of effect"
[109] A="Number of years that impact lasts for" [note] | C="years" | D="Either trained ones revert or they counterfactually change without us"
    B  entered values: B=5
    J  =IF(I109="","", B109+(B109-I109))   <- as written in J109  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J109-$I109)=0,B109, NORMINV(rand(), AVERAGE($B109,(I109+J109)/2), (($J109-$I109)/(1.96*2))))   <- as written in K109  (pattern 2 of 3 in this row)
        values: K=5
    L  =(I109+J109)/2   <- as written in L109  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[110] A="Delay on impact starting from intervention date" | C="years" | D="This is very uncertain. Studies suggest that some of the health benefit has almost immediate impact, some of it may take years to show, and some of the harm of past exposure may be non-reversible" | E="https://www.atsjournals.org/doi/pdf/10.1164/rccm.200503-443oc"
    B  entered values: B=10
    J  =IF(I110="","", B110+(B110-I110))   <- as written in J110  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J110-$I110)=0,B110, NORMINV(rand(), AVERAGE($B110,(I110+J110)/2), (($J110-$I110)/(1.96*2))))   <- as written in K110  (pattern 2 of 3 in this row)
        values: K=10
    L  =(I110+J110)/2   <- as written in L110  (pattern 3 of 3 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[111] C="DALYs/kiln"
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A111  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    B,K  =IF(B109="ongoing", B107/B$39, B107*((1-(1-B$39)^B109))/(B$39)) *(1-B$39)^(B110)   <- as written in B111  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: B=3.180623304, K=56.47901596
    L  =(I111+J111)/2   <- as written in L111  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[114] A="Total impact per person per year"
[115] A="Total net health impact per kiln per year" | C="DALYs/kiln" | D="DALYs averted per kiln"
    B  =B111   <- as written in B115  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=3.180623304
    K  =K111+#REF!-#REF!   <- as written in K115  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I115+J115)/2   <- as written in L115  (pattern 3 of 3 in this row)
        values: L=0
    E:J  EMPTY (no value, no formula)
[118] A="Reach of intervention"
[120]
    A  ="Number of "&$B$5&"s can reach a year when at scale"   <- as written in A120
        values: A=Number of kilns can reach a year when at…
[121] A="Number of kilns reached" | C="count" | D="Best guess of the number of kilns reached by our intervention. Brooks et al had ~ 200 and thought (in communication) that it was reasonable to scale up to 600" | E="Brooks RCT"
    B  entered values: B=500  fmt #,##0
    J  =IF(I121="","", B121+(B121-I121))   <- as written in J121  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J121-$I121)=0,B121, NORMINV(rand(), AVERAGE($B121,(I121+J121)/2), (($J121-$I121)/(1.96*2))))   <- as written in K121  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=500
    L  =(I121+J121)/2   <- as written in L121  (pattern 3 of 3 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[123]
    A  ="Total number of "&$B$5&"s can reach a year when at scale"   <- as written in A123
        values: A=Total number of kilns can reach a year w…
[124] C="kilns/year"
    A  ="Number of "&$B$5&"s reached per year, at scale"   <- as written in A124  (pattern 1 of 4 in this row)
        values: A=Number of kilns reached per year, at sca…
    B  =B121   <- as written in B124  (pattern 2 of 4 in this row)  fmt #,##0
        values: B=500
    K  =#REF!   <- as written in K124  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I124+J124)/2   <- as written in L124  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[127] A="Interim Result 1 – cost effectiveness, at scale, assume success, ignoring counterfactuals"
[128] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$33+B$34*B129   <- as written in B128  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=565226.2295, K=#REF!
    L  =(I128+J128)/2   <- as written in L128  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[129] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B,K  =B124   <- as written in B129  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=500, K=#REF!
    C  =$B$5&"s/year"   <- as written in C129  (pattern 2 of 3 in this row)
        values: C=kilns/year
    L  =(I129+J129)/2   <- as written in L129  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[130] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B,K  =B$115*B129   <- as written in B130  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1590.311652, K=#REF!
    C  =$B$6&"/year"   <- as written in C130  (pattern 2 of 3 in this row)
        values: C=[DALY]/year
    L  =(I130+J130)/2   <- as written in L130  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[131] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B130/(B128/1000)   <- as written in B131  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2.813584312, K=#REF!
    C  =$B$6&"/$1000"   <- as written in C131  (pattern 2 of 3 in this row)
        values: C=[DALY]/$1000
    L  =(I131+J131)/2   <- as written in L131  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[132] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B128/B130   <- as written in B132  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=355.4185299
    C  ="$/"&$B$6   <- as written in C132  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[135] A="% of costs that are fixed"
    B  =B33/B128   <- as written in B135  fmt 0.0%
        values: B=0.4953768693
[138] A="Tractability & counterfactuals"
[139] A="Probability of success etc"
[140] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%"
    B  entered values: B=1  fmt 0%
[141] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  entered values: B=4
[142] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  entered values: B=0.4  fmt 0%
[143] A="Counterfactuals due to change happening anyway"
[144] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted"
    B  entered values: B=0  fmt 0%
[145] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  =IFERROR(LOG(0.5,(1-B144)),"never")   <- as written in B145  fmt 0.0
        values: B=never
[146] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B141&"yrs"   <- as written in A146  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B144)^B141   <- as written in B146  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=0
[147] C="%"
    A  =" In case useful: Total prob. change happens within "&B141&"yrs"   <- as written in A147  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  =1-(1-B140)*(1-B144)^B141   <- as written in B147  (pattern 2 of 2 in this row)  fmt 0.0%
        values: B=1
[149] A="Interim Result 2 – cost effectiveness, at scale"
[150] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B151)   <- as written in B150  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=2.813584312
    C  =$B$6&"/$1000"   <- as written in C150  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[151] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =B$132*1/(B$140*(1-B$146))   <- as written in B151  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=355.4185299
    C  ="$/"&$B$6   <- as written in C151  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[155] A="Timing to scale and discounting"
[156] A="This section provide a check on the timeline, below. The timeline is easier to read and understand and should give the same result. As such keep some of the calcualtions here hidden."
[158] A="Timing for fixed costs"
[159] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
    B  entered values: B=0.04  fmt 0.0%
[160] A="Period [1] – scaling costs"
[161] A="Cost period begins in year __ [fixed]" | C="Year"
    B  entered values: B=1  fmt #,##0
[162] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
    B  entered values: B=2  fmt #,##0
[163] A="Costs at period start" | C="$" | E="-"
    B  =B$13   <- as written in B163  fmt [$$]#,##0
        values: B=130000
[164] A="Costs at period end" | C="$"
    B  =B$14   <- as written in B164  fmt [$$]#,##0
        values: B=280000
[165] A="Step1: Increase per year" | C="$"
    B  =(B164-B163)/(B162-B161)   <- as written in B165  fmt [$$]#,##0
        values: B=150000
[166] A="Step2: Total length of period" | C="years"
    B  =B162-B161+1   <- as written in B166  fmt #,##0.00
        values: B=2
[167] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  =(1-B$159)^B166   <- as written in B167  fmt 0.00%
        values: B=0.9216
[168] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  =((B163*((1-B167)) + B165*((1-B167)/(B$159)-1-(B166-1)*B167)) /(B$159))   <- as written in B168  fmt [$$]#,##0
        values: B=398800
[169] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  =B168*(1-B$159)^(B161-1)   <- as written in B169  fmt [$$]#,##0
        values: B=398800
[170] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B163*((1-(1-B$159)^(B162-B161+1))) + ((B164-B163)/(B162-B161))*((1-(1-B$159)^(B162-B161+1))/(B$159)-1-((B162-B161+1)-1)*(1-B$159)^(B162-B161+1))) /(B$159)) *(1-B$159)^(B161-1)   <- as written in B170  fmt [$$]#,##0
        values: B=398800
[171] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  =IF(B$141<B161,0, IF(B$141>B162,B170, ((B163*((1-(1-B$159)^(B$141-B161+1))) + B165*((1-(1-B$159)^(B$141-B161+1))/(B$159)-1-((B$141-B161+1)-1)*(1-B$159)^(B$141-B161+1))) /(B$159)) *(1-B$159)^(B161-1) ))   <- as written in B171  fmt [$$]#,##0
        values: B=398800
[172] A="Period [2] – ongoing costs"
[173] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
    B  =B$162+1   <- as written in B173  fmt #,##0
        values: B=3
[174] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year"
    B  entered values: B=10
[175] A="Costs each year over period are" | C="$/year"
    B  =B$14   <- as written in B175  fmt [$$]#,##0
        values: B=280000
[176] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B174="ongoing", B175/B$159, B175*((1-(1-B$159)^B174))/(B$159)) - B175*((1-(1-B$159)^(B173-1)))/(B$159))   <- as written in B176  fmt [$$]#,##0
        values: B=1797371.548
[177] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$141<B173,0,IF(B$141>=B174,B176, ( B175*((1-(1-B$159)^B$141))/(B$159) - B175*((1-(1-B$159)^(B173-1)))/(B$159) )))   <- as written in B177  fmt [$$]#,##0
        values: B=505774.08
[179] A="Fixed costs: Other – one off costs"
    B  =IF(B$15=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B179  fmt #,##0
        values: B=← You have $0 one-off costs so can ignor…
[180] A="Costs are spread out starting in year __" | C="Year"
    B  entered values: B=2
[181] A="Costs are spread out ending in year __" | C="Year"
    B  entered values: B=2
[182] A="Costs each year over period are"
    B  =B$15/(B181-B180+1)   <- as written in B182  fmt [$$]#,##0
        values: B=0
[183] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B181="ongoing", B182/B$159, B182*((1-(1-B$159)^B181))/(B$159)) - B182*((1-(1-B$159)^(B180-1)))/(B$159))   <- as written in B183  fmt [$$]#,##0
        values: B=0
[184] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$141<B180,0,IF(B$141>=B181,B183, ( #REF!*((1-(1-B$159)^B$141))/(B$159) - #REF!*((1-(1-B$159)^(B180-1)))/(B$159) )))   <- as written in B184  fmt [$$]#,##0
        values: B=0
[186] A="Timing for impacts and variable costs"
[187] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%"
    B  =INDEX('Country data'!H:H,MATCH(B4,'Country data'!A:A,0))/100   <- as written in B187  fmt 0.00%
        values: B=0.01
[188] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%" | D="DALYs per kiln should remain the same even if the industry grows or shrinks"
    B  entered values: B=0  fmt 0%
[189] A="Effective discount rate, for costs over time" [note]
    B  =B$159   <- as written in B189  fmt 0.0%
        values: B=0.04
[190] A="Effective discount rate, for impacts over time"
    B  =B$39+B$144-(B187+B188)   <- as written in B190  fmt 0.0%
        values: B=0.004
[191] A="Period [1] – initial scaling [scale increases each year]"
[192] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
    B  entered values: B=1  fmt #,##0
[193] A="Number of kilns reached in first year of period 1 [suggest: 0]" [note] | C="Kilns" | D="The first year will be for ground research and intervention design, so no impact expected"
    B  entered values: B=0  fmt #,##0
[194] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
    B  entered values: B=3  fmt #,##0
[195] A="Cost in first year of period"
    B  =B193*$B$28   <- as written in B195  fmt [$$]#,##0
        values: B=0
[196] A="Impact in frist year of period"
    B  =B193*B$115   <- as written in B196  fmt #,##0
        values: B=0
[197]
    A  ="Additional "&$B$5&"s reached per year when at scale"   <- as written in A197  (pattern 1 of 3 in this row)
        values: A=Additional kilns reached per year when a…
    B  =B$124   <- as written in B197  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=500
    C  =$B$5&"/year"   <- as written in C197  (pattern 3 of 3 in this row)
        values: C=kiln/year
[198]
    A  ="Additional "&$B$5&"s reached each year when scaling"   <- as written in A198  (pattern 1 of 3 in this row)
        values: A=Additional kilns reached each year when …
    B  =(B197-B193)/(B194-B192)   <- as written in B198  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=250
    C  =$B$5&"/year"   <- as written in C198  (pattern 3 of 3 in this row)
        values: C=kiln/year
[199] A="Additional cost each year when scaling" | C="$/year"
    B  =B$34*B198   <- as written in B199  fmt [$$]#,##0
        values: B=142613.1148
[200] A="Additional impact each year when scaling"
    B  =B$115*B198   <- as written in B200  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=795.155826
    C  =$B$6&"/year"   <- as written in C200  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[201] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B195*((1-(1-B$189)^(B194-B192+1))) + B199*((1-(1-B$189)^(B194-B192+1))/(B$189)-1-((B194-B192+1)-1)*(1-B$189)^(B194-B192+1))) /(B$189)) *(1-B$189)^(B192-1)   <- as written in B201  fmt [$$]#,##0
        values: B=399773.0833
[202] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B142* IF(B$141<B192,0, IF(B$141>B194,B201, ((B$34*B193*((1-(1-B$189)^(B$141-B192+1))) + B199*((1-(1-B$189)^(B$141-B192+1))/(B$189)-1-((B$141-B192+1)-1)*(1-B$189)^(B$141-B192+1))) /(B$189)) *(1-B$189)^(B192-1) ))   <- as written in B202  fmt [$$]#,##0
        values: B=159909.2333
[203] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B196*((1-(1-B$190)^(B194-B192+1))) + B200*((1-(1-B$190)^(B194-B192+1))/(B$190)-1-((B194-B192+1)-1)*(1-B$190)^(B194-B192+1))) /(B$190)) *(1-B$190)^(B192-1)   <- as written in B203  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2369.589806
    C  =$B$6   <- as written in C203  (pattern 2 of 2 in this row)
        values: C=[DALY]
[204] A="Period [2] – running at scale [scale is now constant each year]"
[205] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
    B  =B$194+1   <- as written in B205  fmt #,##0
        values: B=4
[206] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  =B174   <- as written in B206  fmt #,##0
        values: B=10
[207] A="Annual number of people reached"
    B  =B$124   <- as written in B207  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=500
    C  =$B$5&"/year"   <- as written in C207  (pattern 2 of 2 in this row)
        values: C=kiln/year
[208] A="Annual cost" | C="$/year"
    B  =B$34*B207   <- as written in B208  fmt [$$]#,##0
        values: B=285226.2295
[209] A="Annual Impact"
    B  =B$115*B207   <- as written in B209  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1590.311652
    C  =$B$6&"/year"   <- as written in C209  (pattern 2 of 2 in this row)
        values: C=[DALY]/year
[210] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B206="ongoing", B208/B$189, B208*((1-(1-B$189)^B206))/(B$189)) - B208*((1-(1-B$189)^(B205-1)))/(B$189))   <- as written in B210  fmt [$$]#,##0
        values: B=1568055.184
[211] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$142* IF(B$141<B205,0,IF(B$141>=B206,B210, ( B208*((1-(1-B$189)^B$141))/(B$189) - B208*((1-(1-B$189)^(B205-1)))/(B$189) ) ))   <- as written in B211  fmt [$$]#,##0
        values: B=100939.9654
[212] A="NPV of impact over period [assumes steady]"
    B  =(IF(B206="ongoing", B209/B$190, B209*((1-(1-B$190)^B206))/(B$190)) - B209*((1-(1-B$190)^(B205-1)))/(B$190))   <- as written in B212  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10868.01589
    C  =$B$6   <- as written in C212  (pattern 2 of 2 in this row)
        values: C=[DALY]
[213] A="Total vairable costs"
[214] A="Total NPV of variable costs over period"
    B  =B$201+B$210   <- as written in B214  fmt [$$]#,##0
        values: B=1967828.268
[217] A="Total discounted costs accounting for chance of success"
[218] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$170+B$183+B$176+B$201+B$210   <- as written in B218  fmt [$$]#,##0
        values: B=4163999.816
[219] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$171+B$184+B$177+B$202+B$211   <- as written in B219  fmt [$$]#,##0
        values: B=1165423.279
[220] A="Total expected cost per successful charity" | C="$"
    B  =B218+((1-B$140)/B$140)*B219   <- as written in B220  fmt [$$]#,##0
        values: B=4163999.816
[222] A="Total discounted costs and impact over time"
[223] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B220   <- as written in B223  fmt #,##0
        values: B=4163999.816
[224] A="Total impact, NPV"
    B  =B$203+B$212   <- as written in B224  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=13237.60569
    C  =$B$6   <- as written in C224  (pattern 2 of 2 in this row)
        values: C=[DALY]
[228] A="[OPTIONAL] Costs/savings to governments and other charities"
[229] A="↓ Hidden by default but reveal if you want to use ↓"
[230] A="1. KEY ASSUMPTIONS" [note]
[231] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[232] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[233] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[234] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[236] A="2. NON-CHARITY COSTS" [note]
[237] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[238] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[239] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$5&" per year"   <- as written in A239
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[241] A="3. NON-CHARITY COSTS TIMING"
[242] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[243] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B237*(1-B$159)^(B242-1)   <- as written in B243  fmt [$$]#,##0
        values: B=0
[244] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[245] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B206   <- as written in B245  fmt #,##0
        values: B=10
[246] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B245="ongoing", B238/B$159, B238*((1-(1-B$159)^B245))/(B$159)) - B238*((1-(1-B$159)^(B244-1)))/(B$159))   <- as written in B246  fmt [$$]#,##0
        values: B=0
[247] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$5&" per year"   <- as written in A247
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[248] A="Total variable costs (discounted)" [note] | C="$"
    B  =B239/B$34*B$214*(1-B$189)^B247   <- as written in B248  fmt [$$]#,##0
        values: B=0
[249] A="Total non-charity costs"
    B  =B248+B246+B243   <- as written in B249  fmt [$$]#,##0
        values: B=0
[251] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[252] A="Would this money have been spent anyway?" | B="Yes/no"
[253]
    A:B  =A144   <- as written in A253  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0
[254]
    A:B  =A145   <- as written in A254
        values: A=In case useful: Number yrs until 50%+ ch…, B=never
[255] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[257] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B142/2   <- as written in B257  fmt 0%
        values: B=0.2
[258] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B257*B249   <- as written in B258  fmt [$$]#,##0
        values: B=0
[259] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B249+((1-B$140)/B$140)*B258   <- as written in B259  fmt [$$]#,##0
        values: B=0
[261] A="5. RESULTS"
[262] A="Average consumption in country/location" | C="$"
    B  =(B233*(10^9)*B234)/(B232*(10^6))   <- as written in B262  fmt [$$]#,##0
        values: B=#DIV/0!
[263] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B249*B231/(B232*(10^6))   <- as written in B263  fmt [$$]#,##0.00
        values: B=#DIV/0!
[264] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B263/B262))/ln(2)   <- as written in B264  fmt 0.00000
        values: B=#DIV/0!
[265] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B264*(B232*10^6)   <- as written in B265  fmt 0
        values: B=#DIV/0!
[266] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B265*#REF!   <- as written in B266  fmt 0
        values: B=#DIV/0!
[267]
    A  =$B$6&" total cost/benefit"   <- as written in A267  (pattern 1 of 3 in this row)
        values: A=[DALY] total cost/benefit
    B  =IF(C267="[DALY]",B266,IF(C267="[Consumption doublings]",B265,"please fill"))   <- as written in B267  (pattern 2 of 3 in this row)  fmt 0
        values: B=#DIV/0!
    C  =$B$6   <- as written in C267  (pattern 3 of 3 in this row)
        values: C=[DALY]
[268] A="↑ Hidden by default but reveal if you want to use ↑"
[271] A="Results"
[274] A="Timeline check"
[275] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[277] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$275=$B$161,$B$163,IF(C$275>$B$161,IF($B$162>=C$275,B277+$B$165,0),0))   <- as written in C277  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=280000, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$275=$B$161,$B$163,IF(M$275>$B$161,IF($B$162>=M$275,H277+$B$165,0),0))   <- as written in M277  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$275=$B$161,$B$163,IF(AK$275>$B$161,IF($B$162>=AK$275,AI277+$B$165,0),0))   <- as written in AK277  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[278] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$275>=$B$173,IF(C$275<=$B$174,$B$175,0),0)   <- as written in C278  fmt [$$]#,##0
        values: C=0, D=0, E=280000, F=280000, G=280000, H=280000, M=280000, N=280000, O=280000, P=280000, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[279] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$275>=$B$180,IF(C$275<=$B$181,$B$182,0),0)   <- as written in C279  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[280] A="Total fixed costs"
    B:H,M:AK  =SUM(B277:B279)   <- as written in B280  fmt [$$]#,##0
        values: B=0, C=130000, D=280000, E=280000, F=280000, G=280000, H=280000, M=280000, N=280000, O=280000, P=280000, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[281] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$275=$B$192,$B$195,IF(C$275>$B$192,IF($B$194>=C$275,B281+$B$199,0),0))   <- as written in C281  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=142613.1148, E=285226.2295, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$275=$B$192,$B$195,IF(M$275>$B$192,IF($B$194>=M$275,H281+$B$199,0),0))   <- as written in M281  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$275=$B$192,$B$195,IF(AK$275>$B$192,IF($B$194>=AK$275,AI281+$B$199,0),0))   <- as written in AK281  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[282] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$275>=$B$205,IF(C$275<=$B$206,$B$208,0),0)   <- as written in C282  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=285226.2295, G=285226.2295, H=285226.2295, M=285226.2295, N=285226.2295, O=285226.2295, P=285226.2295, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[283] A="Total Variable costs"
    B:H,M:AK  =SUM(B281:B282)   <- as written in B283  fmt [$$]#,##0
        values: B=0, C=0, D=142613.1148, E=285226.2295, F=285226.2295, G=285226.2295, H=285226.2295, M=285226.2295, N=285226.2295, O=285226.2295, P=285226.2295, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[284] A="Total costs"
    B:H,M:AK  =B280+B283   <- as written in B284  fmt [$$]#,##0
        values: B=0, C=130000, D=422613.1148, E=565226.2295, F=565226.2295, G=565226.2295, H=565226.2295, M=565226.2295, N=565226.2295, O=565226.2295, P=565226.2295, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[285] A="Total costs (if successful) discounted"
    B  =B280 + B283   <- as written in B285  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C280*(1-$B$159)^(C$275-1) + C283*(1-$B$189)^(C$275-1)   <- as written in C285  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=405708.5902, E=520912.4931, F=500075.9934, G=480072.9537, H=460870.0355, M=442435.2341, N=424737.8247, O=407748.3117, P=391438.3793, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK280/$B$159*(1-$B$159)^(AK$275-1) + AK283/$B$159*(1-$B$189)^(AK$275-1)   <- as written in AK285  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[286] A="NPV total costs, if charity successful"
    B  =SUM(B285:AK285)   <- as written in B286  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=4163999.816
    C  =IF(ROUND(B286,0)=ROUND(B218,0),"$","ERROR please check formulas are corect")   <- as written in C286  (pattern 2 of 2 in this row)
        values: C=$
[288] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B275>$B$141,0,B280)   <- as written in B288  fmt [$$]#,##0
        values: B=0, C=130000, D=280000, E=280000, F=280000, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[289] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$275>$B$141,0,$B$142*B283)   <- as written in B289  fmt [$$]#,##0
        values: B=0, C=0, D=57045.2459, E=114090.4918, F=114090.4918, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[290] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B288:B289)   <- as written in B290  fmt [$$]#,##0
        values: B=0, C=130000, D=337045.2459, E=394090.4918, F=394090.4918, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[291] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B288*(1-$B$159)^(B$275-1) + B289*(1-$B$189)^(B$275-1)   <- as written in B291  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=130000, D=323563.4361, E=363193.7972, F=348666.0454, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK288/$B$159*(1-$B$159)^(AK$275-1) + AK289/$B$189*(1-$B$189)^(AK$275-1)   <- as written in AK291  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[292] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B291:AK291)   <- as written in B292  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=1165423.279
    C  =IF(ROUND(B292,0)=ROUND(B219,0),"$","ERROR please check formulas are corect")   <- as written in C292  (pattern 2 of 2 in this row)
        values: C=$
[294] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$275=$B$192,$B$196,IF(C$275>$B$192,IF($B$194>=C$275,B294+$B$200,0),0))   <- as written in C294  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=795.155826, E=1590.311652, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$275=$B$192,$B$196,IF(M$275>$B$192,IF($B$194>=M$275,H294+$B$200,0),0))   <- as written in M294  (pattern 2 of 2 in this row)
        values: M=0
    I:L  EMPTY (no value, no formula)
[295] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$275>=$B$205,IF(C$275<=$B$206,$B$209,0),0)   <- as written in C295
        values: C=0, D=0, E=0, F=1590.311652, G=1590.311652, H=1590.311652, M=1590.311652, N=1590.311652, O=1590.311652, P=1590.311652, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[296] A="Total impact"
    B:H,M:AK  =SUM(B294:B295)   <- as written in B296
        values: B=0, C=0, D=795.155826, E=1590.311652, F=1590.311652, G=1590.311652, H=1590.311652, M=1590.311652, N=1590.311652, O=1590.311652, P=1590.311652, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[297] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C296*(1-$B$190)^(C$275-1)   <- as written in C297  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=791.9752027, E=1577.614604, F=1571.304145, G=1565.018929, H=1558.758853, M=1552.523818, N=1546.313722, O=1540.128467, P=1533.967954, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK296/$B$190*(1-$B$190)^(AK$275-1)   <- as written in AK297  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[298] A="Total impact, NPV"
    B  =SUM(B297:AK297)   <- as written in B298  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=13237.60569
    C  =IF(ROUND(B298,0)=ROUND(B224,0),$B$6,"ERROR please check formulas are corect")   <- as written in C298  (pattern 2 of 2 in this row)
        values: C=[DALY]
[301] A="Result 3 – cost effectiveness, assume sucess" | E="Total impact over 10 years"
[302] A="R3: Total cost, assume success" | C="$"
    B  =B$286   <- as written in B302  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=4163999.816
    E  =sum(B296:P296)   <- as written in E302  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=13517.64904
[303] A="R3: Total reach of charity, assume success (not discounted)"
    B  =SUM(B$283:AG$283)/B$34   <- as written in B303  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4250
    C  =$B$5&" reached"   <- as written in C303  (pattern 2 of 2 in this row)
        values: C=kiln reached
[304] A="R3: Total impact, assume success"
    B  =B$298   <- as written in B304  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=13237.60569
    C  =$B$6   <- as written in C304  (pattern 2 of 2 in this row)
        values: C=[DALY]
[305] A="R3: Cost effectiveness per year, assume success (Impact/$1000)"
    B  =B304/(B302/1000)   <- as written in B305  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3.179060106
    C  =$B$6&"/$1000"   <- as written in C305  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[306] A="R3: Cost effectiveness per year, assume success ($/Impact)"
    B  =B302/B304   <- as written in B306  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=314.558381
    C  ="$/"&$B$6   <- as written in C306  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
[309] A="** Result 4 – cost effectiveness FINAL RESULT **"
[310] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$286+((1-B$140)/B$140)*B$292   <- as written in B310  fmt [$$]#,##0
        values: B=4163999.816
[311] A="R4: Total impact"
    B  =B$298   <- as written in B311  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=13237.60569
    C  =$B$6   <- as written in C311  (pattern 2 of 2 in this row)
        values: C=[DALY]
[312] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B311/(B310/1000)   <- as written in B312  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3.179060106
    C  =$B$6&"/$1000"   <- as written in C312  (pattern 2 of 2 in this row)
        values: C=[DALY]/$1000
[313] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B310/B311   <- as written in B313  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=314.558381
    C  ="$/"&$B$6   <- as written in C313  (pattern 2 of 2 in this row)
        values: C=$/[DALY]
```
