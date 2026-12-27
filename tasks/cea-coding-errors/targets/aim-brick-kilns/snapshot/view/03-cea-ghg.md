# CEA-GHG

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Units" | D="Description" | E="Source" | F="Reviewer notes" | G="Replies" | H="→" | I="Min (p05)" | J="Max (p95)" | L="Midpoint" | M="← Hidden optional uncertinaty modelling"
[2]
    A  ='CEA-Health'!A2   <- as written in A2
        values: A=Description of intervention
[3] A="Training owners and operators of zigzag kilns to use them efficiently" | I="Welcome to AIM's new uncertainty modelling!! Steps 0-4 to filling this out:"
[4] A="Geographic focus:" [note] | B="IND-Uttar Pradesh" | I="0. This is very optional." [note]
[5] A="Beneficiary – this CEA models the costs effect and reach per:" [note] | B="kiln" | I="1. Add your best guess 90% confidence intervals." [note]
[6] A="Impact – this CEA models the impact in terms of:" | B="CO2e" | I="2. Nice but not required if midpoint equals Column B." [note]
[7] I="3. Column K should match formulas in Column B." [note]
    A  ="Estimate: $/tCO2e in: " & B4   <- as written in A7  (pattern 1 of 2 in this row)
        values: A=Estimate: $/tCO2e in: IND-Uttar Pradesh
    B  =B321   <- as written in B7  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: B=2.158609867
[9] A="Costs of intervention"
[11] A="1. FIXED COSTS"
[12] A="Fixed costs in [first] year [Suggest: $130,000]" | C="$" | D="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k"
    B  ='CEA-Health'!B13   <- as written in B12  (pattern 1 of 4 in this row)  fmt [$$]#,##0
        values: B=130000
    I  entered values: I=60000  fmt [$$]#,##0
    J  =IF(I12="","", B12+(B12-I12))   <- as written in J12  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: J=200000
    K  =IF(($J12-$I12)=0,B12, NORMINV(rand(), AVERAGE($B12,(I12+J12)/2), (($J12-$I12)/(1.96*2))))   <- as written in K12  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=124461.6236
    L  =(I12+J12)/2   <- as written in L12  (pattern 4 of 4 in this row)  fmt [$$]#,##0
        values: L=130000
    E:H  EMPTY (no value, no formula)
[13] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | C="$" | D="Standard estimate (from Joey)"
    B  ='CEA-Health'!B14   <- as written in B13  (pattern 1 of 4 in this row)  fmt [$$]#,##0
        values: B=280000
    I  entered values: I=120000  fmt [$$]#,##0
    J  =IF(I13="","", B13+(B13-I13))   <- as written in J13  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: J=440000
    K  =IF(($J13-$I13)=0,B13, NORMINV(rand(), AVERAGE($B13,(I13+J13)/2), (($J13-$I13)/(1.96*2))))   <- as written in K13  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=169390.1937
    L  =(I13+J13)/2   <- as written in L13  (pattern 4 of 4 in this row)  fmt [$$]#,##0
        values: L=280000
    E:H  EMPTY (no value, no formula)
[14] A="Additional upfront fixed costs before reaching scale [Normally: $0]" | C="$"
    B  ='CEA-Health'!B15   <- as written in B14  (pattern 1 of 4 in this row)  fmt [$$]#,##0
        values: B=0
    I  entered values: I=0  fmt [$$]#,##0
    J  =IF(I14="","", B14+(B14-I14))   <- as written in J14  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: J=0
    K  =IF(($J14-$I14)=0,B14, NORMINV(rand(), AVERAGE($B14,(I14+J14)/2), (($J14-$I14)/(1.96*2))))   <- as written in K14  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=0
    L  =(I14+J14)/2   <- as written in L14  (pattern 4 of 4 in this row)  fmt [$$]#,##0
        values: L=0
    D:H  EMPTY (no value, no formula)
[16] A="2. VARIABLE CHARITY COSTS"
[17] A="Training per kiln"
[18] D="Estimate from Brooks 2025, adjusted for country (based on salary of mechanical engineer). Includes training materials, venue costs, enginers, travel and food for participants, training sessions, staff time to provide ongoing support. Other factors that affect cost ratios include density of kilns/general transport costs" | E="https://www.science.org/doi/10.1126/science.adr7394 p.5"
    A  ="Cost of intervention per Kiln - Bangladesh"   <- as written in A18  (pattern 1 of 5 in this row)
        values: A=Cost of intervention per Kiln - Banglade…
    B  entered values: B=486  fmt [$$]#,##0
    C  ="$/Kiln"   <- as written in C18  (pattern 2 of 5 in this row)
        values: C=$/Kiln
    J  =IF(I18="","", B18+(B18-I18))   <- as written in J18  (pattern 3 of 5 in this row)  fmt [$$]#,##0
        values: J=
    K  =IF(($J18-$I18)=0,B18, NORMINV(rand(), AVERAGE($B18,(I18+J18)/2), (($J18-$I18)/(1.96*2))))   <- as written in K18  (pattern 4 of 5 in this row)  fmt [$$]#,##0
        values: K=486
    L  =(I18+J18)/2   <- as written in L18  (pattern 5 of 5 in this row)  fmt [$$]#,##0
        values: L=0
    F:I  EMPTY (no value, no formula)
[19] A="proportion of cost for engineers" | E="Guess"
    B  ='CEA-Health'!B20   <- as written in B19  fmt 0%
        values: B=0.3
[20] A="Engineer cost per kiln - Bangladesh"
    B  =B19*B18   <- as written in B20  fmt [$$]#,##0
        values: B=145.8
[21] A="non-engineer cost per kiln - Bangladesh"
    B  =B18-B20   <- as written in B21  fmt [$$]#,##0
        values: B=340.2
[22] A="multiplication factor - engineer salary" | D="Engineer costs differ across contexts, so we adjust the engineer portion of the variable costs. The factor is based on median salaries for mechanical engineers found on payscale. See tab 'Data: engineer costs" for sources for each country" | E="See tab 'Data: engineer costs" for sources for each country"
    B  =INDEX('Country data'!D:D,MATCH(B4,'Country data'!A:A,0))   <- as written in B22  fmt #,##0.00
        values: B=2.557377049
[23]
    A  ="Engineer cost per kiln:" & B4   <- as written in A23  (pattern 1 of 2 in this row)
        values: A=Engineer cost per kiln:IND-Uttar Pradesh
    B  =B22*B20   <- as written in B23  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: B=372.8655738
[24]
    A  ="Total cost per kiln: " & B4   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=Total cost per kiln: IND-Uttar Pradesh
    B  =B23+B21   <- as written in B24  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: B=713.0655738
[26] A="Discount for AIM efficiency" | D="Subjective estimate from Filip and Morgan"
    B  entered values: B=0.2  fmt 0%
[27] C="$/kiln"
    A  ="Total cost per "&$B$5   <- as written in A27  (pattern 1 of 4 in this row)
        values: A=Total cost per kiln
    B  =B24*(1-B26)   <- as written in B27  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: B=570.452459
    K  =K18+IF(#REF!="",0,#REF!/#REF!)   <- as written in K27  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: K=#REF!
    L  =(I27+J27)/2   <- as written in L27  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[28]
    B  ='CEA-Health'!B29   <- as written in B28  fmt [$$]#,##0
        values: B=
[29] A="Note: costs to government (or other charities) are captured in the section below (not here)"
    B  ='CEA-Health'!B30   <- as written in B29  fmt [$$]#,##0
        values: B=
[30]
    B  ='CEA-Health'!B31   <- as written in B30  fmt [$$]#,##0
        values: B=
[31] A="TOTAL CHARITY COSTS WHEN AT SCALE"
    B  ='CEA-Health'!B32   <- as written in B31  fmt [$$]#,##0
        values: B=
[32] A="Total fixed costs when at scale" | C="$"
    B  ='CEA-Health'!B33   <- as written in B32  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=280000
    K  =K13   <- as written in K32  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: K=169390.1937
    L  =(I32+J32)/2   <- as written in L32  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[33] C="$"
    A  ="Total variable cost per "&$B$5   <- as written in A33  (pattern 1 of 3 in this row)
        values: A=Total variable cost per kiln
    B,K  =B27   <- as written in B33  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: B=570.452459, K=#REF!
    L  =(I33+J33)/2   <- as written in L33  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[36]
    A  ="Effects per Kiln"   <- as written in A36
        values: A=Effects per Kiln
[37] A="GWP timeline used in effect size calculations" | B="GWP-100" | D="We model two different ways of accounting for black carbon (BC) and sulfur dioxide (SO2) emissions: 1. Accounting for CO2, BC, and SO2 under a 20-year timeframe (i.e. GWP-20) 2. Accounting for CO2, BC, and SO2 under a 100-year timeframe (i.e. GWP-100). Standard reporting of the warming potential of GHGs is over a 100-year timeframe due to the long half-life of CO2 and its cumulative global-warming…"
[39] A="Key assumptions / data"
[40] A="CO2 Emissions of Poorly Operating Zigzag" | C="tons" | D="emissions by control kilns over the entire season in Brooks et al 2025" | E="https://www.science.org/doi/10.1126/science.adr7394 Supplementary materials table S12" | G="t PM2.5"
    B  entered values: B=1903.12  fmt #,##0
    F  entered values: F=23300
[41] A="PM2.5 emissions of poorly operating zigzag kiln" | C="tons" | D="emissions by control kilns over the entire season in Brooks et al 2025 Note: Modal et al. 2024 has 1428 to 2856 tons per day. from 19579 kilns; that's 13 tons/season (for 200 days/season) I'd trust the actual measurement (our source) to the estimate, but if they are right then the pollution is greater and potential efficiency gains too. In other words our PM2.5 estimate is conservative Mondal et a…" | E="https://www.science.org/doi/10.1126/science.adr7394 Supplementary materials table S13" | G="t SO2"
    B  entered values: B=5.02  fmt #,##0.00
    F  entered values: F=15500
[42] A="SO2 emissions of poorly operating zigzag kilns" | C="tons" | G="t BC"
    B  =('CEA-Health'!B78/'CEA-Health'!B76)/1000   <- as written in B42  fmt #,##0.00
        values: B=4.478841739
    F  entered values: F=6000
[43] A="Portion of PM 2.5 that is black carbon" | C="percent" | D="What proportion of PM2.5 emissions are black carbon. This is a reasonable (I think) guess based on the percentages given in the cited factsheets for three types of kiln: - 11% for FCBTK - 4% for natural-draught zigzag - 8% for induced-draught zigzag But note that this can vary hugely: "Measurements in South Asian kilns show that about two thirds of the particulate matter was black carbon on averag…" | E="https://www.ccacoalition.org/sites/default/files/resources//Bricks-SEA.pdf" | G="tCO2"
    B  entered values: B=0.08  fmt 0%
    F  entered values: F=1800000
[45] A="Conversion factor (global warming potential, GWP) of black carbon to CO2" | D="1 ton of BC is equivalent to this many tons CO2 on a 100-year scale in terms of Global Warming Potential." | E="IPCC, but page 7 of this: https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf"
    B  entered values: B=460  fmt #,##0
[47] A="Reduction in CO2 emissions" | C="percent" | D="percentage reduction in tons of CO2 for the season from brooks paper" | E="Brooks RCT p. 37 Table S12"
    B  entered values: B=0.09  fmt 0.0%
    I:J  entered values: I=0.04, J=0.14  fmt 0%
    F:H  EMPTY (no value, no formula)
[48] A="Reduction in PM2.5 emissions" | C="percent" | D="percentage reduction in tons of CO2 for the season from brooks paper" | E="Brooks RCT p. 38 Table S13"
    B  entered values: B=0.09  fmt 0.0%
    I  entered values: I=0.1  fmt #,##0.000
    J  =IF(I48="","", B48+(B48-I48))   <- as written in J48  (pattern 1 of 3 in this row)  fmt #,##0.000
        values: J=0.08
    K  =IF(($J48-$I48)=0,B48, NORMINV(rand(), AVERAGE($B48,(I48+J48)/2), (($J48-$I48)/(1.96*2))))   <- as written in K48  (pattern 2 of 3 in this row)  fmt 0.000
        values: K=#NUM!
    L  =(I48+J48)/2   <- as written in L48  (pattern 3 of 3 in this row)
        values: L=0.09
    F:H  EMPTY (no value, no formula)
[49] A="Discount rate for impacts [1.5% for health, 4% for icome/other]" | C="% discounted"
    B  ='CEA-Health'!B39   <- as written in B49  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.014
    I  entered values: I=0.01  fmt 0.0%
    J  =IF(I49="","", B49+(B49-I49))   <- as written in J49  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=0.018
    K  =IF(($J49-$I49)=0,B49, NORMINV(rand(), AVERAGE($B49,(I49+J49)/2), (($J49-$I49)/(1.96*2))))   <- as written in K49  (pattern 3 of 4 in this row)  fmt 0.00%
        values: K=0.01334912835
    L  =(I49+J49)/2   <- as written in L49  (pattern 4 of 4 in this row)
        values: L=0.014
    D:H  EMPTY (no value, no formula)
[51] A="GWP of black carbon"
[52] A="GWP-20 of black carbon" | E="https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf (page 7), also IPCC"
    B  entered values: B=1600
[53] A="GWP-100 of black carbon" | E="https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf (page 7), also IPCC"
    B  entered values: B=460
[55] A="GWP of sulfur oxides"
[56] A="GWP-20 of SO2" | E="https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf (page 7), also IPCC"
    B  entered values: B=-140
[57] A="GWP-100 of SO2" | E="https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf (page 7), also IPCC"
    B  entered values: B=-40
[59] A="Effect 1 - CO2"
[60] A="Baseline emissions and reduction after training"
[61] A="CO2 emissions of poorly operating zigzag" | C="tCO2/kiln/year"
    B  =B40   <- as written in B61  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1903.12
    J  =IF(I61="","", B61+(B61-I61))   <- as written in J61  (pattern 2 of 4 in this row)  fmt #,##0
        values: J=
    K  =IF(($J61-$I61)=0,B61, NORMINV(rand(), AVERAGE($B61,(I61+J61)/2), (($J61-$I61)/(1.96*2))))   <- as written in K61  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=1903.12
    L  =(I61+J61)/2   <- as written in L61  (pattern 4 of 4 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[62] A="reduction in CO2 emissions after intervention"
    B  =B48   <- as written in B62  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.09
    J  =IF(I62="","", B62+(B62-I62))   <- as written in J62  (pattern 2 of 4 in this row)  fmt 0.0%
        values: J=
    K  =IF(($J62-$I62)=0,B62, NORMINV(rand(), AVERAGE($B62,(I62+J62)/2), (($J62-$I62)/(1.96*2))))   <- as written in K62  (pattern 3 of 4 in this row)  fmt 0.0%
        values: K=0.09
    L  =(I62+J62)/2   <- as written in L62  (pattern 4 of 4 in this row)
        values: L=0
    C:I  EMPTY (no value, no formula)
[63] A="reduction in effect size from rebound effect" | C="% change" | D="reduction in effect due to rebound."
    B  ='CEA-Health'!B102   <- as written in B63  fmt 0.00%
        values: B=-0.05
[64] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change" | D="Estimate is based on one study - increased risk of it being an overestimate"
    B  ='CEA-Health'!B103   <- as written in B64  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=-0.2
    J  =IF(I64="","", B64+(B64-I64))   <- as written in J64  (pattern 2 of 4 in this row)  fmt 0%
        values: J=
    K  =IF(($J64-$I64)=0,B64, NORMINV(rand(), AVERAGE($B64,(I64+J64)/2), (($J64-$I64)/(1.96*2))))   <- as written in K64  (pattern 3 of 4 in this row)  fmt 0%
        values: K=-0.2
    L  =(I64+J64)/2   <- as written in L64  (pattern 4 of 4 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[65] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change" | D="The intervention may be less effective in other locations"
    B  ='CEA-Health'!B104   <- as written in B65  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=-0.2
    J  =IF(I65="","", B65+(B65-I65))   <- as written in J65  (pattern 2 of 4 in this row)  fmt 0%
        values: J=
    K  =IF(($J65-$I65)=0,B65, NORMINV(rand(), AVERAGE($B65,(I65+J65)/2), (($J65-$I65)/(1.96*2))))   <- as written in K65  (pattern 3 of 4 in this row)  fmt 0%
        values: K=-0.2
    L  =(I65+J65)/2   <- as written in L65  (pattern 4 of 4 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[66] A="Discounted effect size"
    B  =B62*(1+B63)*(1+B64)*(1+B65)   <- as written in B66  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.05472
    K  =K62*(1+K64)*(1+K65)   <- as written in K66  (pattern 2 of 3 in this row)  fmt 0.0%
        values: K=0.0576
    L  =(I66+J66)/2   <- as written in L66  (pattern 3 of 3 in this row)
        values: L=0
    C:J  EMPTY (no value, no formula)
[67] A="Interim result"
[68] C="tCO2/kiln/year"
    A  ="Impact per "&$B$5&" per year"   <- as written in A68  (pattern 1 of 4 in this row)
        values: A=Impact per kiln per year
    B  =B61*B66   <- as written in B68  (pattern 2 of 4 in this row)  fmt #,##0
        values: B=104.1387264
    K  =K61   <- as written in K68  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=1903.12
    L  =(I68+J68)/2   <- as written in L68  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[69] A="Timing of effect"
[70] A="Number of years that impact lasts for [Suggest: 1-40; Min: 1]" [note] | C="years" | D="Either trained ones revert or they counterfactually change without us"
    B  entered values: B=5
    J  =IF(I70="","", B70+(B70-I70))   <- as written in J70  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J70-$I70)=0,B70, NORMINV(rand(), AVERAGE($B70,(I70+J70)/2), (($J70-$I70)/(1.96*2))))   <- as written in K70  (pattern 2 of 3 in this row)
        values: K=5
    L  =(I70+J70)/2   <- as written in L70  (pattern 3 of 3 in this row)
        values: L=0
    E:I  EMPTY (no value, no formula)
[71] A="Delay on impact starting from intervention date [Suggest: 0]" | C="years"
    B  entered values: B=0
    J  =IF(I71="","", B71+(B71-I71))   <- as written in J71  (pattern 1 of 3 in this row)
        values: J=
    K  =IF(($J71-$I71)=0,B71, NORMINV(rand(), AVERAGE($B71,(I71+J71)/2), (($J71-$I71)/(1.96*2))))   <- as written in K71  (pattern 2 of 3 in this row)
        values: K=0
    L  =(I71+J71)/2   <- as written in L71  (pattern 3 of 3 in this row)
        values: L=0
    D:I  EMPTY (no value, no formula)
[72] C="tCO2/kiln"
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A72  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    B,K  =IF(B70="ongoing", B68/B$49, B68*((1-(1-B$49)^B70))/(B$49)) *(1-B$49)^(B71)   <- as written in B72  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=506.3168974, K=9264.918838
    L  =(I72+J72)/2   <- as written in L72  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[74] A="Effect 2 : Black Carbon"
[75] A="Baseline emissions and reduction after training"
[76] A="PM2.5 emissions of poorly operating zigzag" | C="tons/kiln/year"
    B  =B41   <- as written in B76  fmt #,##0.00
        values: B=5.02
[77] A="Black Carbon emissions of poorly operating zigzag" | C="tons/kiln/year"
    B  =B76*B43   <- as written in B77  fmt #,##0.00
        values: B=0.4016
[78] A="Black carbon emissions of poorly operating zigzag, CO2 equivalent" | C="tCO2e/kiln/year" | D="Tons of CO2 that black carbon is equivalent to in terms of global warming potential on the specified time period (either a 20-year or 100-year time period)"
    B  =IF(B37="GWP-100", B77*B53, IF(B37="GWP-20", B77*B52, "error"))   <- as written in B78  fmt #,##0.00
        values: B=184.736
[79] A="reduction in black carbon emissions after intervention" | C="% reduction"
    B  =B48   <- as written in B79  fmt 0.0%
        values: B=0.09
[80] A="reduction in effect size from rebound effect" | C="% change" | D="reduction in effect due to rebound."
    B  =B63   <- as written in B80  fmt 0.00%
        values: B=-0.05
[81] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change"
    B  =B64   <- as written in B81  fmt 0.0%
        values: B=-0.2
[82] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change"
    B  =B65   <- as written in B82  fmt 0.0%
        values: B=-0.2
[83] A="Discounted effect size" | C="% reduction"
    B  =B79*(1+B80)*(1+B81)*(1+B82)   <- as written in B83  fmt 0.0%
        values: B=0.05472
[84] A="Interim result"
[85] C="tCO2e/kiln/year" | D="equivalent tCO2 reduced by the intervention (due to reduction in black carbon)"
    A  ="Impact per "&$B$5&" per year"   <- as written in A85  (pattern 1 of 2 in this row)
        values: A=Impact per kiln per year
    B  =B78*B83   <- as written in B85  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=10.10875392
[86] A="Timing of effect"
[87] A="Number of years that impact lasts for [Suggest: 1-40; Min: 1]" [note] | C="years"
    B  entered values: B=5
[88] A="Delay on impact starting from intervention date [Suggest: 0]" | C="years"
    B  entered values: B=0
[89] C="tCO2e/kiln"
    A  ="Value of impact in year of intervention (discounted), per "&$B$5   <- as written in A89  (pattern 1 of 2 in this row)
        values: A=Value of impact in year of intervention …
    B  =IF(B87="ongoing", B85/B$49, B85*((1-(1-B$49)^B87))/(B$49)) *(1-B$49)^(B88)   <- as written in B89  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=49.14821891
[91] A="Effect 3: SO2"
[92] A="Estimate #1"
[93] A="Sustained emissions decrease in East Asia" | C="Tg SO2/year" | D="NB 1 Tg = 1 million tons" | E="https://www.nature.com/articles/s43247-025-02527-3"
    B  entered values: B=20  fmt #,##0
[94] A="Associated temperature change" | C="degrees celcius" | D="SO2 is a very short-lasting pollutant (haf-life is ~1 day). As opposed to CO2, the effect of reducing it is >not< cumulative; instead, a >sustained< reduction in SO2 results in a fixed increase in global temperatures" | E="https://www.nature.com/articles/s43247-025-02527-3"
    B  entered values: B=0.07  fmt #,##0.00
[95] A="Annual SO2 emissions decrease due to intervention, per kiln per year" | C="tSO2 per kiln per year"
    B  ='CEA-Health'!B78/1000   <- as written in B95  fmt #,##0.00
        values: B=0.5150668
[96] A="Global temperature change due to training one kiln, pear year" | C="degrees celcius/kiln" | D="Assuming a linear relationship between SO2 reduction and its warming effect"
    B  =B95/(B93*10^6)*B94   <- as written in B96  fmt 0.00E+00
        values: B=1.8027338e-09
[97] A="Number of years that impact lasts for" | C="years" | D="We assume that we counterfactually only reduce emissions for 5 years"
    B  entered values: B=5
[98] A="Global temperature change due to training one kiln, on a 20 or 100-year basis (depending on input in cell B39)" | C="degrees celcius/kiln" | D="We divide the expected counterfactuals years of impact of reduced SO2 emissions by the timeframe we are considering The longer timeframe of 100 years spreads the impact of reduced SO2 emissions over a 100-year timeline, given that this is the standard GWP timeframe for GHGs. Due to SO2's very short half-life, most of its "cooling" effect occurs within the first few years, and therefore, its atmosp…"
    B  =IF(B37="GWP-100", B96*B97/100, IF(B37="GWP-20", B96*B97/20, "error"))   <- as written in B98  fmt 0.00E+00
        values: B=0
[100] A="How many tons of CO2 would we need to achieve this warming?"
[101] A="Total historical CO2 emissions" | C="tCO2" | E="https://ourworldindata.org/contributed-most-global-co2"
    B  =1.5*10^12   <- as written in B101  fmt 0.00E+00
        values: B=1.5e+12
[102] A="Total historical warming" | C="degrees Celcius" | D="Note that we can very roughly assume that this has been caused by only CO2, as CH4 roughly offsets SO2, and the rest is minor https://en.wikipedia.org/wiki/Radiative_forcing#/media/File:Physical_Drivers_of_climate_change.svg" | E="https://climate.nasa.gov/vital-signs/global-temperature/?intent=121"
    B  entered values: B=1.47  fmt #,##0.00
[103] A="Degrees of warming per ton of CO2" | C="degrees Celcius/tCO2"
    B  =B102/B101   <- as written in B103  fmt 0.00E+00
        values: B=0
[104] A="Tons of CO2 needed to achieve the same warming as the SO2 reduction from one kiln" | C="tCO2/kiln" | D="I.e., the SO2-reduction effect is equivalent to releasing this many tons of CO2"
    B  =B98/B103   <- as written in B104  fmt #,##0
        values: B=91.97621429
[106] A="SO2 effect expressed in tCO2e, expressed on a 20- or 100-year basis" | C="tCO2e/kiln" | D="Negative because it has a warming effect"
    B  =-B104   <- as written in B106  fmt #,##0
        values: B=-91.97621429
[108] A="Estimate #2"
[109] A="SO2 emissions of poorly operating zigzag" | C="tons/kiln/year"
    B  =B42   <- as written in B109  fmt #,##0.00
        values: B=4.478841739
[110] A="SO2 emissions of poorly operating zigzag, CO2 equivalent" | C="tCO2e/kiln/year"
    B  =IF(B37="GWP-100", B109*B57, IF(B37="GWP-20", B109*B56, "error"))   <- as written in B110  fmt #,##0.00
        values: B=-179.1536696
[111] A="reduction in SO2 emissions after intervention" | C="% reduction" | D="Assumign the SO2 reduction is proportional to the reduction in coal use" | E="https://www.nber.org/papers/w32794"
    B  entered values: B=0.115  fmt 0.0%
[112] A="reduction in effect size from rebound effect" | C="% change"
    B  =B63   <- as written in B112  fmt 0.00%
        values: B=-0.05
[113] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change"
    B  entered values: B=-0.2  fmt 0.0%
[114] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change"
    B  entered values: B=-0.2  fmt 0.0%
[115] A="Discounted effect size" | C="% reduction"
    B  =B111*(1+B112)*(1+B113)*(1+B114)   <- as written in B115  fmt 0.0%
        values: B=0.06992
[117] C="tCO2e/kiln/year"
    A  ="Impact per "&$B$5&" per year"   <- as written in A117  (pattern 1 of 2 in this row)
        values: A=Impact per kiln per year
    B  =B110*B115   <- as written in B117  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=-12.52642458
[119] A="Number of years that impact lasts for [Suggest: 1-40; Min: 1]" [note] | C="years"
    B  entered values: B=5
[120] A="Delay on impact starting from intervention date [Suggest: 0]" | C="years"
    B  entered values: B=0
[121] A="SO2 effect expressed in tCO2e, expressed on a 20- or 100-year basis" | C="tCO2e/kiln"
    B  =IF(B119="ongoing", B117/B$49, B117*((1-(1-B$49)^B119))/(B$49)) *(1-B$49)^(B120)   <- as written in B121  fmt #,##0
        values: B=-60.90280385
[123] A="Average"
[124] A="SO2 effect expressed in tCO2e, expressed on a 20- or 100-year basis (average)" | C="tCO2e/kiln"
    B  =AVERAGE(B106,B121)   <- as written in B124  fmt #,##0
        values: B=-76.43950907
[126] A="Total impact per person per year"
[127] A="Total net GHG impact per kiln per year" | C="tCO2e/kiln"
    B  =B72+B89+B106   <- as written in B127  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=463.488902
    K  =K72+K75-#REF!   <- as written in K127  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I127+J127)/2   <- as written in L127  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[130] A="Reach of intervention"
[132]
    A  ="Number of "&$B$5&"s can reach a year when at scale"   <- as written in A132
        values: A=Number of kilns can reach a year when at…
[133] A="number of kilns reached" | C="count" | D="Best guess of the number of kilns reached by our intervention. Brooks et al had ~ 200 and thought (in communication) that it was reasonable to scale up to 600" | E="Brooks RCT; guess"
    B  entered values: B=500  fmt #,##0
    J  =IF(I133="","", B133+(B133-I133))   <- as written in J133  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=
    K  =IF(($J133-$I133)=0,B133, NORMINV(rand(), AVERAGE($B133,(I133+J133)/2), (($J133-$I133)/(1.96*2))))   <- as written in K133  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=500
    L  =(I133+J133)/2   <- as written in L133  (pattern 3 of 3 in this row)
        values: L=0
    F:I  EMPTY (no value, no formula)
[135]
    A  ="Total number of "&$B$5&"s can reach a year when at scale"   <- as written in A135
        values: A=Total number of kilns can reach a year w…
[136] C="kilns/year"
    A  ="Number of "&$B$5&"s reached per year, at scale"   <- as written in A136  (pattern 1 of 4 in this row)
        values: A=Number of kilns reached per year, at sca…
    B  =B133   <- as written in B136  (pattern 2 of 4 in this row)  fmt #,##0
        values: B=500
    K  =#REF!   <- as written in K136  (pattern 3 of 4 in this row)  fmt #,##0
        values: K=#REF!
    L  =(I136+J136)/2   <- as written in L136  (pattern 4 of 4 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[139] A="Interim Result 1 – cost effectiveness, at scale, assume success, ignoring counterfactuals"
[140] A="R1: Cost per year, at scale, assume success, ignore counterfactuals (charity costs only)" | C="$/year"
    B,K  =B$32+B$33*B141   <- as written in B140  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=565226.2295, K=#REF!
    L  =(I140+J140)/2   <- as written in L140  (pattern 2 of 2 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[141] A="R1: Number reached per year, at scale, assume success, ignore counterfactuals"
    B,K  =B136   <- as written in B141  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=500, K=#REF!
    C  =$B$5&"s/year"""   <- as written in C141  (pattern 2 of 3 in this row)
        values: C=kilns/year"
    L  =(I141+J141)/2   <- as written in L141  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[142] A="R1: Impact per year, at scale, assume success, ignore counterfactuals"
    B,K  =B$127*B141   <- as written in B142  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=231744.451, K=#REF!
    C  =$B$6&"/year"   <- as written in C142  (pattern 2 of 3 in this row)
        values: C=CO2e/year
    L  =(I142+J142)/2   <- as written in L142  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[143] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals (Impact/$1000)"
    B,K  =B142/(B140/1000)   <- as written in B143  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=410.0030022, K=#REF!
    C  =$B$6&"/$1000"   <- as written in C143  (pattern 2 of 3 in this row)
        values: C=CO2e/$1000
    L  =(I143+J143)/2   <- as written in L143  (pattern 3 of 3 in this row)
        values: L=0
    D:J  EMPTY (no value, no formula)
[144] A="R1: Cost effectiveness per year, at scale, assume success, ignore counterfactuals ($/Impact)"
    B  =B140/B142   <- as written in B144  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=2.439006531
    C  ="$/"&$B$6   <- as written in C144  (pattern 2 of 2 in this row)
        values: C=$/CO2e
[148] A="Tractability & counterfactuals"
[149] A="Probability of success etc"
[150] A="Probability of success [suggest: 100% for direct, 25% for policy]" [note] | C="%"
    B  ='CEA-Health'!B140   <- as written in B150  fmt 0%
        values: B=1
[151] A="Last year charity runs if unsuccessful [suggest: 4]" [note] | C="years"
    B  ='CEA-Health'!B141   <- as written in B151
        values: B=4
[152] A="If charity fails, what % of variable costs are spent [Suggest: 40%]" [note]
    B  ='CEA-Health'!B142   <- as written in B152  fmt 0%
        values: B=0.4
[153] A="Counterfactuals due to change happening anyway"
[154] A="Probability change happens anyway, per year [suggest: 0% for direct, suggest 1%-7% for policy]" [note] | C="% discounted"
    B  ='CEA-Health'!B144   <- as written in B154  fmt 0%
        values: B=0
[155] A="In case useful: Number yrs until 50%+ change happens anyway" [note] | C="years"
    B  ='CEA-Health'!B145   <- as written in B155  fmt 0%
        values: B=never
[156] C="%"
    A  =" In case useful: Total prob. change happens anyway within "&B151&"yrs"   <- as written in A156  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  ='CEA-Health'!B146   <- as written in B156  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0
[157] C="%"
    A  =" In case useful: Total prob. change happens within "&B151&"yrs"   <- as written in A157  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: A=In case useful: Total prob. change happe…
    B  ='CEA-Health'!B147   <- as written in B157  (pattern 2 of 2 in this row)  fmt 0%
        values: B=1
[159] A="Interim Result 2 – cost effectiveness, at scale"
[160] A="R2: Cost effectiveness per year, at scale (Impact/$1000)"
    B  =1000*(1/B161)   <- as written in B160  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=410.0030022
    C  =$B$6&"/$1000"   <- as written in C160  (pattern 2 of 2 in this row)
        values: C=CO2e/$1000
[161] A="R2: Cost effectiveness per year, at scale ($/Impact)"
    B  =B$144*1/(B$150*(1-B$156))   <- as written in B161  (pattern 1 of 2 in this row)  fmt [$$]#,##0.0
        values: B=2.439006531
    C  ="$/"&$B$6   <- as written in C161  (pattern 2 of 2 in this row)
        values: C=$/CO2e
[165] A="Timing to scale and discounting"
[166] A="This section provide a check on the timeline, below. The timeline is easier to read and understand and should give the same result. As such keep some of the calcualtions here hidden."
[168] A="Timing for fixed costs"
[169] A="Discount rate, for fixed costs [keep fixed in all CEAs]" | C="% discounted"
    B  ='CEA-Health'!B159   <- as written in B169  fmt 0.0%
        values: B=0.04
[170] A="Period [1] – scaling costs"
[171] A="Cost period begins in year __ [fixed]" | C="Year"
    B  ='CEA-Health'!B161   <- as written in B171  fmt #,##0
        values: B=1
[172] A="Cost period ends in year __ [suggest: 2-5; min: 2]" [note] | C="Year"
    B  ='CEA-Health'!B162   <- as written in B172  fmt #,##0
        values: B=2
[173] A="Costs at period start" | C="$" | E="-"
    B  ='CEA-Health'!B163   <- as written in B173  fmt #,##0
        values: B=130000
[174] A="Costs at period end" | C="$"
    B  ='CEA-Health'!B164   <- as written in B174  fmt #,##0
        values: B=280000
[175] A="Step1: Increase per year" | C="$"
    B  ='CEA-Health'!B165   <- as written in B175  fmt #,##0
        values: B=150000
[176] A="Step2: Total length of period" | C="years"
    B  ='CEA-Health'!B166   <- as written in B176  fmt #,##0
        values: B=2
[177] A="Step3: Cumulative discount multiplier over period" | C="%"
    B  ='CEA-Health'!B167   <- as written in B177  fmt #,##0
        values: B=0.9216
[178] A="Step4: Total fixed costs of period at starting year of period" | C="$" | D="Formula based on SUM (a+kb)r^k, where k is variable 0→year ("Step2:...") and a is base cost ("Cost at period start") and b is annual addition ("Step1: ...") and r is the discount rate"
    B  ='CEA-Health'!B168   <- as written in B178  fmt #,##0
        values: B=398800
[179] A="Step5: Discount to turn into a NPV if period not begin in yr1" | C="$" | D="This should equal the line below"
    B  ='CEA-Health'!B169   <- as written in B179  fmt #,##0
        values: B=398800
[180] A="NPV of fixed costs over period, if successful [assumes increasing]" [note] | C="$"
    B  ='CEA-Health'!B170   <- as written in B180  fmt #,##0
        values: B=398800
[181] A="NPV of fixed costs over period, if not successful [assumes increasing]" | C="$"
    B  ='CEA-Health'!B171   <- as written in B181  fmt #,##0
        values: B=398800
[182] A="Period [2] – ongoing costs"
    B  ='CEA-Health'!B172   <- as written in B182  fmt #,##0
        values: B=
[183] A="Cost period begins in year ___ [previous period end +1]" | C="Year"
    B  ='CEA-Health'!B173   <- as written in B183  fmt #,##0
        values: B=3
[184] A="Cost period ends on year ___ OR "ongoing" [suggest: 16]" | C="Year"
    B  ='CEA-Health'!B174   <- as written in B184  fmt #,##0
        values: B=10
[185] A="Costs each year over period are" | C="$/year"
    B  ='CEA-Health'!B175   <- as written in B185  fmt #,##0
        values: B=280000
[186] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  ='CEA-Health'!B176   <- as written in B186  fmt #,##0
        values: B=1797371.548
[187] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  ='CEA-Health'!B177   <- as written in B187  fmt #,##0
        values: B=505774.08
[188]
    B  ='CEA-Health'!B178   <- as written in B188  fmt #,##0
        values: B=
[189] A="Fixed costs: Other – one off costs"
    B  =IF(B$14=0,"← You have $0 one-off costs so can ignore and hide this","")   <- as written in B189  fmt #,##0
        values: B=← You have $0 one-off costs so can ignor…
[190] A="Costs are spread out starting in year __" | C="Year"
    B  ='CEA-Health'!B180   <- as written in B190  fmt #,##0
        values: B=2
[191] A="Costs are spread out ending in year __" | C="Year"
    B  ='CEA-Health'!B181   <- as written in B191  fmt #,##0
        values: B=2
[192] A="Costs each year over period are"
    B  =B$14/(B191-B190+1)   <- as written in B192  fmt [$$]#,##0
        values: B=0
[193] A="NPV of fixed costs over period, if successful [assumes steady]" | C="$"
    B  =(IF(B191="ongoing", B192/B$169, B192*((1-(1-B$169)^B191))/(B$169)) - B192*((1-(1-B$169)^(B190-1)))/(B$169))   <- as written in B193  fmt [$$]#,##0
        values: B=0
[194] A="NPV of fixed costs over period, if not successful [assumes steady]" | C="$"
    B  =IF(B$151<B190,0,IF(B$151>=B191,B193, ( #REF!*((1-(1-B$169)^B$151))/(B$169) - #REF!*((1-(1-B$169)^(B190-1)))/(B$169) )))   <- as written in B194  fmt [$$]#,##0
        values: B=0
[196] A="Timing for impacts and variable costs"
[197] A="Impacted population growth rate [if relevant, e.g. +5% if intervention drives national policy change that affects the whole country and the country has a 5% population growth]" | C="%"
    B  =INDEX('Country data'!H:H,MATCH(B4,'Country data'!A:A,0))/100   <- as written in B197  fmt 0.00%
        values: B=0.01
[198] A="DALY rate change over time [if relevant, e.g. -2.5% if infant mortality is decreasing by 2.5% per year]" | C="%"
    B  ='CEA-Health'!B188   <- as written in B198  fmt 0%
        values: B=0
[199] A="Effective discount rate, for costs over time" [note]
    B  =B$169   <- as written in B199  fmt 0.0%
        values: B=0.04
[200] A="Effective discount rate, for impacts over time"
    B  =B$49+B$154-(B197+B198)   <- as written in B200  fmt 0.0%
        values: B=0.004
[201] A="Period [1] – initial scaling [scale increases each year]"
[202] A="Impact period begins in year __ [suggest: 0, suggest range 0-2]" [note] | C="Year"
    B  ='CEA-Health'!B192   <- as written in B202  fmt #,##0
        values: B=1
[203] A="Number of kilns reached in first year of period 1 [suggest: 0]" [note] | C="People"
    B  ='CEA-Health'!B193   <- as written in B203  fmt #,##0
        values: B=0
[204] A="Impact period ends (reaches end costs) in year __ [suggest: 2-8]" | C="Year"
    B  ='CEA-Health'!B194   <- as written in B204  fmt #,##0
        values: B=3
[205] A="Cost in first year of period"
    B  =B203*$B$27   <- as written in B205  fmt [$$]#,##0
        values: B=0
[206] A="Impact in frist year of period"
    B  =B203*B$127   <- as written in B206  fmt #,##0
        values: B=0
[207]
    A  ="Additional "&$B$5&"s reached per year when at scale"   <- as written in A207  (pattern 1 of 3 in this row)
        values: A=Additional kilns reached per year when a…
    B  =B$136   <- as written in B207  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=500
    C  =$B$5&"/year"   <- as written in C207  (pattern 3 of 3 in this row)
        values: C=kiln/year
[208]
    A  ="Additional "&$B$5&"s reached each year when scaling"   <- as written in A208  (pattern 1 of 3 in this row)
        values: A=Additional kilns reached each year when …
    B  =(B207-B203)/(B204-B202)   <- as written in B208  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=250
    C  =$B$5&"/year"   <- as written in C208  (pattern 3 of 3 in this row)
        values: C=kiln/year
[209] A="Additional cost each year when scaling" | C="$/year"
    B  =B$33*B208   <- as written in B209  fmt [$$]#,##0
        values: B=142613.1148
[210] A="Additional impact each year when scaling"
    B  =B$127*B208   <- as written in B210  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=115872.2255
    C  =$B$6&"/year"   <- as written in C210  (pattern 2 of 2 in this row)
        values: C=CO2e/year
[211] A="NPV of variable costs over period, if successful [assumes increasing]" [note] | C="$"
    B  =((B205*((1-(1-B$199)^(B204-B202+1))) + B209*((1-(1-B$199)^(B204-B202+1))/(B$199)-1-((B204-B202+1)-1)*(1-B$199)^(B204-B202+1))) /(B$199)) *(1-B$199)^(B202-1)   <- as written in B211  fmt [$$]#,##0
        values: B=399773.0833
[212] A="NPV of variable costs over period, if not successful [assumes increasing]" [note] | C="$"
    B  =B152* IF(B$151<B202,0, IF(B$151>B204,B211, ((B$33*B203*((1-(1-B$199)^(B$151-B202+1))) + B209*((1-(1-B$199)^(B$151-B202+1))/(B$199)-1-((B$151-B202+1)-1)*(1-B$199)^(B$151-B202+1))) /(B$199)) *(1-B$199)^(B202-1) ))   <- as written in B212  fmt [$$]#,##0
        values: B=159909.2333
[213] A="NPV of impact over period [assumes increasing]" [note]
    B  =((B206*((1-(1-B$200)^(B204-B202+1))) + B210*((1-(1-B$200)^(B204-B202+1))/(B$200)-1-((B204-B202+1)-1)*(1-B$200)^(B204-B202+1))) /(B$200)) *(1-B$200)^(B202-1)   <- as written in B213  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=345302.9399
    C  =$B$6   <- as written in C213  (pattern 2 of 2 in this row)
        values: C=CO2e
[214] A="Period [2] – running at scale [scale is now constant each year]"
[215] A="Impact period begins on year ___ [previous period end +1]" | C="Year"
    B  =B$204+1   <- as written in B215  fmt #,##0
        values: B=4
[216] A="Impact period ends on year ___ OR "ongoing"" | C="Year"
    B  ='CEA-Health'!B206   <- as written in B216  fmt #,##0
        values: B=10
[217] A="Annual number of people reached"
    B  =B$136   <- as written in B217  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=500
    C  =$B$5&"/year"   <- as written in C217  (pattern 2 of 2 in this row)
        values: C=kiln/year
[218] A="Annual cost" | C="$/year"
    B  =B$33*B217   <- as written in B218  fmt [$$]#,##0
        values: B=285226.2295
[219] A="Annual Impact"
    B  =B$127*B217   <- as written in B219  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=231744.451
    C  =$B$6&"/year"   <- as written in C219  (pattern 2 of 2 in this row)
        values: C=CO2e/year
[220] A="NPV of variable costs over period [assumes steady]" | C="$"
    B  =(IF(B216="ongoing", B218/B$199, B218*((1-(1-B$199)^B216))/(B$199)) - B218*((1-(1-B$199)^(B215-1)))/(B$199))   <- as written in B220  fmt [$$]#,##0
        values: B=1568055.184
[221] A="NPV of variable costs over period, if not successful [assumes steady]" | C="$"
    B  =B$152* IF(B$151<B215,0,IF(B$151>=B216,B220, ( B218*((1-(1-B$199)^B$151))/(B$199) - B218*((1-(1-B$199)^(B215-1)))/(B$199) ) ))   <- as written in B221  fmt [$$]#,##0
        values: B=100939.9654
[222] A="NPV of impact over period [assumes steady]"
    B  =(IF(B216="ongoing", B219/B$200, B219*((1-(1-B$200)^B216))/(B$200)) - B219*((1-(1-B$200)^(B215-1)))/(B$200))   <- as written in B222  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1583716.231
    C  =$B$6   <- as written in C222  (pattern 2 of 2 in this row)
        values: C=CO2e
[223] A="Total vairable costs"
[224] A="Total NPV of variable costs over period"
    B  =B$211+B$220   <- as written in B224  fmt [$$]#,##0
        values: B=1967828.268
[227] A="Total discounted costs accounting for chance of success"
[228] A="NPV total costs, if charity successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$180+B$193+B$186+B$211+B$220   <- as written in B228  fmt [$$]#,##0
        values: B=4163999.816
[229] A="NPV total costs, if charity not successful" | C="$" | D="Note: this is calculated here but should match the figure from the timeline below"
    B  =B$181+B$194+B$187+B$212+B$221   <- as written in B229  fmt [$$]#,##0
        values: B=1165423.279
[230] A="Total expected cost per successful charity" | C="$"
    B  =B228+((1-B$150)/B$150)*B229   <- as written in B230  fmt [$$]#,##0
        values: B=4163999.816
[232] A="Total discounted costs and impact over time"
[233] A="Total costs, NPV, incorporating chance of success" | C="$"
    B  =B230   <- as written in B233  fmt #,##0
        values: B=4163999.816
[234] A="Total impact, NPV"
    B  =B$213+B$222   <- as written in B234  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1929019.171
    C  =$B$6   <- as written in C234  (pattern 2 of 2 in this row)
        values: C=CO2e
[237] A="[OPTIONAL] Costs/savings to governments and other charities"
[238] A="↓ Hidden by default but reveal if you want to use ↓"
[239] A="1. KEY ASSUMPTIONS" [note]
[240] A="How much we value government money as a transfer to individuals" | C="%" | D="Should explain this"
    B  entered values: B=0.33  fmt 0%
[241] A="Population [MILLIONS] of country (or state or where money spent)" | C="MN people"
[242] A="GDP [BILLIONS] in country (or state or where money spent)" | C="BN $"
[243] A="Household consumption, percent of GDP in country (or state etc)"
    B  entered values: B=0.57  fmt 0%
[245] A="2. NON-CHARITY COSTS" [note]
[246] A="One off fixed costs//savings to government or other charities" [note] | C="$"
    B  entered values: B=0  fmt [$$]#,##0
[247] A="Annual fixed costs/savings to government or other charities per year" [note] | C="$/year"
    B  entered values: B=0  fmt [$$]#,##0
[248] C="$/year"
    A  ="Variable costs to government or othe charities per "&$B$5&" per year"   <- as written in A248
        values: A=Variable costs to government or othe cha…
    B  entered values: B=0  fmt [$$]#,##0
[250] A="3. NON-CHARITY COSTS TIMING"
[251] A="Timing of: one off fixed costs/savings to gov or other charities" | C="year"
    B  entered values: B=3
[252] A="Total one-off fixed costs (discounted)" | C="$"
    B  =B246*(1-B$169)^(B251-1)   <- as written in B252  fmt [$$]#,##0
        values: B=0
[253] A="Start timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  entered values: B=4
[254] A="End timing of: annual fixed costs/savings to gov or others per year" | C="year"
    B  =B216   <- as written in B254  fmt #,##0
        values: B=10
[255] A="Total annual fixed costs (discounted)" | C="$"
    B  =(IF(B254="ongoing", B247/B$169, B247*((1-(1-B$169)^B254))/(B$169)) - B247*((1-(1-B$169)^(B253-1)))/(B$169))   <- as written in B255  fmt [$$]#,##0
        values: B=0
[256] C="years"
    A  ="Delay on variable costs to gov or others per "&$B$5&" per year"   <- as written in A256
        values: A=Delay on variable costs to gov or others…
    B  entered values: B=3
[257] A="Total variable costs (discounted)" [note] | C="$"
    B  =B248/B$33*B$224*(1-B$199)^B256   <- as written in B257  fmt [$$]#,##0
        values: B=0
[258] A="Total non-charity costs"
    B  =B257+B255+B252   <- as written in B258  fmt [$$]#,##0
        values: B=0
[260] A="4. NON-CHARITY COSTS COUNTERFACTUALS"
[261] A="Would this money have been spent anyway?" | B="Yes/no"
[262]
    A:B  =A154   <- as written in A262  fmt #,##0.00
        values: A=Probability change happens anyway, per y…, B=0
[263]
    A:B  =A155   <- as written in A263
        values: A=In case useful: Number yrs until 50%+ ch…, B=never
[264] A="Total spending NPV"
    B  entered values: B=100000  fmt 0%
[266] A="If charity fails, what % are spent [Suggest: 0% policy, 0-40% other]" [note] | C="%"
    B  =B152/2   <- as written in B266  fmt 0%
        values: B=0.2
[267] A="Total non-charity costs, if charity not successful" | C="$"
    B  =B266*B258   <- as written in B267  fmt [$$]#,##0
        values: B=0
[268] A="Total expected non-charity cost per successful charity" | C="$"
    B  =B258+((1-B$150)/B$150)*B267   <- as written in B268  fmt [$$]#,##0
        values: B=0
[270] A="5. RESULTS"
[271] A="Average consumption in country/location" | C="$"
    B  =(B242*(10^9)*B243)/(B241*(10^6))   <- as written in B271  fmt [$$]#,##0
        values: B=#DIV/0!
[272] A="Decrease/increase in comsumption per person" [note] | C="$"
    B  =-B258*B240/(B241*(10^6))   <- as written in B272  fmt [$$]#,##0.00
        values: B=#DIV/0!
[273] A="Consumption doublings per person" | C="counsumption doublings per person"
    B  =ln(1+(B272/B271))/ln(2)   <- as written in B273  fmt 0.00000
        values: B=#DIV/0!
[274] A="Consumption doublings total cost/benefit" | C="counsumption doublings per person"
    B  =B273*(B241*10^6)   <- as written in B274  fmt 0
        values: B=#DIV/0!
[275] A="DALY equivalent total cost/benefits" | C="DALYs"
    B  =B274*B$48   <- as written in B275  fmt 0
        values: B=#DIV/0!
[276]
    A  =$B$6&" total cost/benefit"   <- as written in A276  (pattern 1 of 2 in this row)
        values: A=CO2e total cost/benefit
    B  entered values: B=0  fmt 0
    C  =$B$6   <- as written in C276  (pattern 2 of 2 in this row)
        values: C=CO2e
[277] A="↑ Hidden by default but reveal if you want to use ↑"
[279] A="Results"
[282] A="Timeline check"
[283] A="Year" [note]
    B:H,M:AJ  entered values: B=0, C=1, D=2, E=3, F=4, G=5, H=6, M=7, N=8, O=9, P=10, Q=11, R=12, S=13, T=14, U=15, V=16, W=17, X=18, Y=19, Z=20, AA=21, AB=22, AC=23, AD=24, AE=25, AF=26, AG=27, AH=28, AI=29, AJ=30
    AK  entered values: AK=31  fmt ##" +"
    I:L  EMPTY (no value, no formula)
[285] A="Fixed costs: Period [1] – scaling costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$283=$B$171,$B$173,IF(C$283>$B$171,IF($B$172>=C$283,B285+$B$175,0),0))   <- as written in C285  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=280000, E=0, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$283=$B$171,$B$173,IF(M$283>$B$171,IF($B$172>=M$283,H285+$B$175,0),0))   <- as written in M285  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$283=$B$171,$B$173,IF(AK$283>$B$171,IF($B$172>=AK$283,AI285+$B$175,0),0))   <- as written in AK285  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[286] A="Fixed costs: Period [2] – ongoing costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$283>=$B$183,IF(C$283<=$B$184,$B$185,0),0)   <- as written in C286  fmt [$$]#,##0
        values: C=0, D=0, E=280000, F=280000, G=280000, H=280000, M=280000, N=280000, O=280000, P=280000, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[287] A="Fixed costs: Other – one off costs"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$283>=$B$190,IF(C$283<=$B$191,$B$192,0),0)   <- as written in C287  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[288] A="Total fixed costs"
    B:H,M:AK  =SUM(B285:B287)   <- as written in B288  fmt [$$]#,##0
        values: B=0, C=130000, D=280000, E=280000, F=280000, G=280000, H=280000, M=280000, N=280000, O=280000, P=280000, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[289] A="Variable costs: Period [1] – initial scaling"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,N:AJ  =IF(C$283=$B$202,$B$205,IF(C$283>$B$202,IF($B$204>=C$283,B289+$B$209,0),0))   <- as written in C289  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: C=0, D=142613.1148, E=285226.2295, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    M  =IF(M$283=$B$202,$B$205,IF(M$283>$B$202,IF($B$204>=M$283,H289+$B$209,0),0))   <- as written in M289  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: M=0
    AK  =IF(AK$283=$B$202,$B$205,IF(AK$283>$B$202,IF($B$204>=AK$283,AI289+$B$209,0),0))   <- as written in AK289  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[290] A="Variable costs: Period [2] – running at scale"
    B  entered values: B=0  fmt [$$]#,##0
    C:H,M:AK  =IF(C$283>=$B$215,IF(C$283<=$B$216,$B$218,0),0)   <- as written in C290  fmt [$$]#,##0
        values: C=0, D=0, E=0, F=285226.2295, G=285226.2295, H=285226.2295, M=285226.2295, N=285226.2295, O=285226.2295, P=285226.2295, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[291] A="Total Variable costs"
    B:H,M:AK  =SUM(B289:B290)   <- as written in B291  fmt [$$]#,##0
        values: B=0, C=0, D=142613.1148, E=285226.2295, F=285226.2295, G=285226.2295, H=285226.2295, M=285226.2295, N=285226.2295, O=285226.2295, P=285226.2295, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[292] A="Total costs"
    B:H,M:AK  =B288+B291   <- as written in B292  fmt [$$]#,##0
        values: B=0, C=130000, D=422613.1148, E=565226.2295, F=565226.2295, G=565226.2295, H=565226.2295, M=565226.2295, N=565226.2295, O=565226.2295, P=565226.2295, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[293] A="Total costs (if successful) discounted"
    B  =B288 + B291   <- as written in B293  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=0
    C:H,M:AJ  =C288*(1-$B$169)^(C$283-1) + C291*(1-$B$199)^(C$283-1)   <- as written in C293  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=130000, D=405708.5902, E=520912.4931, F=500075.9934, G=480072.9537, H=460870.0355, M=442435.2341, N=424737.8247, O=407748.3117, P=391438.3793, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK288/$B$169*(1-$B$169)^(AK$283-1) + AK291/$B$169*(1-$B$199)^(AK$283-1)   <- as written in AK293  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[294] A="NPV total costs, if charity successful"
    B  =SUM(B293:AK293)   <- as written in B294  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=4163999.816
    C  =IF(ROUND(B294,0)=ROUND(B228,0),"$","ERROR please check formulas are corect")   <- as written in C294  (pattern 2 of 2 in this row)
        values: C=$
[296] A="Total fixed costs (if unsuccessful)"
    B:H,M:AG  =IF(B283>$B$151,0,B288)   <- as written in B296  fmt [$$]#,##0
        values: B=0, C=130000, D=280000, E=280000, F=280000, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[297] A="Total variable costs (if unsuccessful)"
    B:H,M:AG  =IF(B$283>$B$151,0,$B$152*B291)   <- as written in B297  fmt [$$]#,##0
        values: B=0, C=0, D=57045.2459, E=114090.4918, F=114090.4918, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    I:L  EMPTY (no value, no formula)
[298] A="Total costs (if unsuccessful)"
    B:H,M:AK  =SUM(B296:B297)   <- as written in B298  fmt [$$]#,##0
        values: B=0, C=130000, D=337045.2459, E=394090.4918, F=394090.4918, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[299] A="Total costs (if unsuccessful) disocunted"
    B:H,M:AJ  =B296*(1-$B$169)^(B$283-1) + B297*(1-$B$199)^(B$283-1)   <- as written in B299  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=0, C=130000, D=323563.4361, E=363193.7972, F=348666.0454, G=0, H=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK296/$B$169*(1-$B$169)^(AK$283-1) + AK297/$B$199*(1-$B$199)^(AK$283-1)   <- as written in AK299  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[300] A="NPV total costs, if charity unsuccessful"
    B  =SUM(B299:AK299)   <- as written in B300  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=1165423.279
    C  =IF(ROUND(B300,0)=ROUND(B229,0),"$","ERROR please check formulas are corect")   <- as written in C300  (pattern 2 of 2 in this row)
        values: C=$
[302] A="Impact: Period [1] – initial scaling"
    B  entered values: B=0
    C:H,N:AK  =IF(C$283=$B$202,$B$206,IF(C$283>$B$202,IF($B$204>=C$283,B302+$B$210,0),0))   <- as written in C302  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=115872.2255, E=231744.451, F=0, G=0, H=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    M  =IF(M$283=$B$202,$B$206,IF(M$283>$B$202,IF($B$204>=M$283,H302+$B$210,0),0))   <- as written in M302  (pattern 2 of 2 in this row)
        values: M=0
    I:L  EMPTY (no value, no formula)
[303] A="Impact: Period [2] – running at scale"
    B  entered values: B=0
    C:H,M:AK  =IF(C$283>=$B$215,IF(C$283<=$B$216,$B$219,0),0)   <- as written in C303
        values: C=0, D=0, E=0, F=231744.451, G=231744.451, H=231744.451, M=231744.451, N=231744.451, O=231744.451, P=231744.451, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[304] A="Total impact"
    B:H,M:AK  =SUM(B302:B303)   <- as written in B304  fmt #,##0
        values: B=0, C=0, D=115872.2255, E=231744.451, F=231744.451, G=231744.451, H=231744.451, M=231744.451, N=231744.451, O=231744.451, P=231744.451, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
    I:L  EMPTY (no value, no formula)
[305] A="Total impact, discounted"
    B  entered values: B=0
    C:H,M:AJ  =C304*(1-$B$200)^(C$283-1)   <- as written in C305  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=0, D=115408.7366, E=229894.2033, F=228974.6265, G=228058.728, H=227146.4931, M=226237.9071, N=225332.9555, O=224431.6237, P=223533.8972, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
    AK  =AK304/$B$200*(1-$B$200)^(AK$283-1)   <- as written in AK305  (pattern 2 of 2 in this row)  fmt #,##0
        values: AK=0
    I:L  EMPTY (no value, no formula)
[306] A="Total impact, NPV"
    B  =SUM(B305:AK305)   <- as written in B306  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1929019.171
    C  =IF(ROUND(B306,0)=ROUND(B234,0),$B$6,"ERROR please check formulas are corect")   <- as written in C306  (pattern 2 of 2 in this row)
        values: C=CO2e
[308] E="Average of the top 5 locations"
[309] A="Result 3 – cost effectiveness, assume sucess" | F="500 kilns" | M="1000 kilns"
[310] A="R3: Total cost, assume success" | C="$" | F="GWP-20" | G="GWP-100" | M="GWP-20" | N="GWP-100"
    B  =B$294   <- as written in B310  fmt [$$]#,##0
        values: B=4163999.816
[311] A="R3: Total reach of charity, assume success (not discounted)" | E="IND-Uttar Pradesh"
    B  =SUM(B$291:AG$291)/B$33   <- as written in B311  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4250
    C  =$B$5&" reached"   <- as written in C311  (pattern 2 of 2 in this row)
        values: C=kiln reached
    F:G,M:N  entered values: F=4.602370965, G=2.158609867, M=3.388682611, N=1.589364216  fmt [$$]#,##0.00
    D,H:L  EMPTY (no value, no formula)
[312] A="R3: Total impact, assume success" | E="IND-Bihar"
    B  =B$306   <- as written in B312  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1929019.171
    C  =$B$6   <- as written in C312  (pattern 2 of 2 in this row)
        values: C=CO2e
    F:G,M:N  entered values: F=4.50230753, G=2.111677988, M=3.315006842, N=1.554808713  fmt [$$]#,##0.00
    D,H:L  EMPTY (no value, no formula)
[313] A="R3: Cost effectiveness per year, assume success (Impact/$1000)" | E="PAK-Punjab"
    B  =B312/(B310/1000)   <- as written in B313  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=463.2611086
    C  =$B$6&"/$1000"   <- as written in C313  (pattern 2 of 2 in this row)
        values: C=CO2e/$1000
    F:G,M:N  entered values: F=3.534638217, G=1.657820499, M=2.414424103, N=1.132416255  fmt [$$]#,##0.00
    D,H:L  EMPTY (no value, no formula)
[314] A="R3: Cost effectiveness per year, assume success ($/Impact)" | E="IND-Haryana"
    B  =B310/B312   <- as written in B314  (pattern 1 of 2 in this row)  fmt [$$]#,##0.0
        values: B=2.158609867
    C  ="$/"&$B$6   <- as written in C314  (pattern 2 of 2 in this row)
        values: C=$/CO2e
    F:G,M:N  entered values: F=4.559225472, G=2.138373713, M=3.356914988, N=1.574464525  fmt [$$]#,##0.00
    D,H:L  EMPTY (no value, no formula)
[315] E="IND-Punjab"
    F:G,M:N  entered values: F=4.692304129, G=2.200790433, M=3.454899557, N=1.620421372  fmt [$$]#,##0.00
    H:L  EMPTY (no value, no formula)
[317] A="** Result 4 – cost effectiveness FINAL RESULT **"
    F:G,I:N  =AVERAGE(F311:F315)   <- as written in F317  fmt [$$]#,##0.00
        values: F=4.378169263, G=2.0534545, I=#DIV/0!, J=#DIV/0!, K=#DIV/0!, L=#DIV/0!, M=3.18598562, N=1.494295016
    H  EMPTY (no value, no formula)
[318] A="R4: Total cost (per successful charity)" | C="$"
    B  =B$294+((1-B$150)/B$150)*B$300   <- as written in B318  fmt [$$]#,##0
        values: B=4163999.816
[319] A="R4: Total impact"
    B  =B$306   <- as written in B319  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1929019.171
    C  =$B$6   <- as written in C319  (pattern 2 of 2 in this row)
        values: C=CO2e
[320] A="R4: Cost effectiveness per year (Impact/$1000)"
    B  =B319/(B318/1000)   <- as written in B320  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=463.2611086
    C  =$B$6&"/$1000"   <- as written in C320  (pattern 2 of 2 in this row)
        values: C=CO2e/$1000
[321] A="R4: Cost effectiveness per year ($/Impact)"
    B  =B318/B319   <- as written in B321  (pattern 1 of 2 in this row)  fmt [$$]#,##0.0
        values: B=2.158609867
    C  ="$/"&$B$6   <- as written in C321  (pattern 2 of 2 in this row)
        values: C=$/CO2e
```
