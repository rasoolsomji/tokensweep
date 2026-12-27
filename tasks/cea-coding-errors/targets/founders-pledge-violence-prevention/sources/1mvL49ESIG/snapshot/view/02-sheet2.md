# Sheet2

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Impact" | B="Low bound estimate" | C="Best guess estimate" | D="Upper bound estimate" | F="Source" | G="Notes"
[2] A="Physical health effects (to woman)"
[3] A="Direct experience of violence"
[4] A="Estimated disability weight mild violence" | E="disability weight" | F="Subjective estimate, but bearing in mind that the disability weight of chickenpox and impetigo are 0.006, and moderate lower back pain is 0.054" | G="https://ghdx.healthdata.org/record/ihme-data/gbd-2019-disability-weights"
    B:C  entered values: B=0.001, C=0.004  fmt 0.000
    D  entered values: D=0.007
[5] A="Estimated disability weight severe violence" | E="disability weight" | F="Subjective estimate, but bearing in mind that the disability weight of chickenpox and impetigo are 0.006, and moderate lower back pain is 0.054" | G="https://ghdx.healthdata.org/record/ihme-data/gbd-2019-disability-weights"
    B:C  entered values: B=0.024, C=0.054  fmt 0.000
    D  entered values: D=0.084
[6] A="Percentage violence that is mild" | E="%" | F="McClintock et al. 2022 (for best guess estimate)"
    B:D  entered values: B=0.9, C=0.7, D=0.55  fmt 0%
[7] A="Percentage violence that is severe" | E="%" | F="McClintock et al. 2022 (for best guess estimate)"
    B:D  entered values: B=0.01, C=0.3, D=0.45  fmt 0%
[8] A="Total DALY impact: experience of violence" | E="DALY"
    B:D  =(B6*B4)+(B7*B5)   <- as written in B8  fmt 0.000
        values: B=0.00114, C=0.019, D=0.04165
[10] A="HIV risk"
[11] A="Relative risk HIV from IPV" | E="relative risk" | F="Li et al. 2014"
    B:D  entered values: B=1.22, C=1.22, D=1.22  fmt 0.000
[12] A="Internal validity adjustment"
    B:D  entered values: B=0.6, C=0.7, D=1  fmt 0%
[13] A="Adjusted relative risk HIV from IPV"
    B:D  =(B11-1)*B12   <- as written in B13  fmt 0%
        values: B=0.132, C=0.154, D=0.22
[14] A="Baseline HIV prevalence" | E="%" | F="https://data.worldbank.org/indicator/SH.DYN.AIDS.ZS?locations=KE (for best guess, I used Kenya as example)"
    B:D  entered values: B=0.01, C=0.04, D=0.13  fmt 0%
[15] A="Risk attributable to VAWG" | E="proportion"
    B:D  =B13*B14   <- as written in B15  fmt 0.000
        values: B=0.00132, C=0.00616, D=0.0286
[16] A="DALY burden HIV" | E="DALY" | F="https://www.healthdata.org/results/gbd_summaries/2019/intimate-partner-violence-level-2-riskand CE analysis" | G="https://docs.google.com/spreadsheets/d/1KFi1YrBzwXIgcs-Q_epufZKOWV2LgJ5PcrtBT0GyZHQ/edit#gid=902914931. I took this value direct from CE's spreadsheet, which links to GBD estimates"
    B:C  entered values: B=8.463, C=8.463  fmt 0.000
    D  entered values: D=8.463
[17] A="Total length of violent relationship" | E="years" | F="subjective estimate" | G="I assume (very simplistically) that HIV impacts scale linearly with length of time in relationship. So to find the effect of 1 year of VAWG, I divide the total risk by the relationship length (so shorter relationship = greater per year impact)"
    B:D  entered values: B=12, C=5, D=2  fmt 0
[18] A="Total per year DALY impact: HIV" | E="DALY"
    B:D  =B15*B16/B17   <- as written in B18  fmt 0.000
        values: B=0.00093093, C=0.010426416, D=0.1210209
[20] A="Unintended pregnancy risk"
[21] A="Increased risk of unintended pregnancy (study estimate)" | E="percentage points" | F="Gao et al 2008"
    B:C  entered values: B=13.6, C=13.6  fmt 0.0
    D  entered values: D=13.6
[22] A="Is it causal' discount" | E="%" | F="For this (and other impacts where causality is unclear), I assumed in the lower bound estimate that the effect was not causal. In the upper bound estimate, I assume that it is causal."
    B:D  entered values: B=0, C=0.5, D=1  fmt 0%
[23] A="Internal validity discount" | E="%" | F="Heavily discounted due to risk of confounds"
    B:D  entered values: B=0, C=0.5, D=0.3  fmt 0%
[24] A="Adjusted increased risk" | E="percentage points"
    B:D  =B21*B23*B22   <- as written in B24  fmt 0.00
        values: B=0, C=3.4, D=4.08
[25] A="Fertility rate Africa" | E="children" | F="https://data.worldbank.org/indicator/SP.DYN.TFRT.IN?locations=ZG"
    B:C  entered values: B=4.6, C=4.6  fmt 0.0
    D  entered values: D=4.6
[26] A="No. of years a woman is in relationship over lifetime" | E="years" | G="subjective estimate, but using data point that average life expectancy for a woman in Uganda is 65"
    B:C  entered values: B=60, C=55  fmt 0
    D  entered values: D=40
[27] A="Implied average births per relationship-year" | E="births/year"
    B:D  =B25/B26   <- as written in B27  fmt 0.000
        values: B=0.07666666667, C=0.08363636364, D=0.115
[28] A="Unintended births due to VAWG per year, per woman" | E="unintended births/ year" | F="would love sanity check on maths here"
    B:D  =B27*(B24/100)   <- as written in B28  fmt 0.000
        values: B=0, C=0.002843636364, D=0.004692
[29] A="Maternal mortality ratio, Africa" | E="ratio" | F="https://data.worldbank.org/indicator/SH.STA.MMRT?locations=ZG"
    B:D  entered values: B=0.00545, C=0.00545, D=0.00545  fmt 0.000
[30] A="Deaths due to unintended births from VAWG, per year and per woman" | E="deaths/year/woman"
    B:D  =B29*B28   <- as written in B30  fmt 0.000
        values: B=0, C=1.549781818e-05, D=2.55714e-05
[31] A="Total DALY impact: maternal mortality through unintended pregancy" | E="DALY"
    B:D  =B30*41.1   <- as written in B31  fmt 0.000
        values: B=0, C=0.0006369603273, D=0.00105098454
[32] A="Total physIcal health burden" | E="DALY"
    B:D  =B18+B8+B31   <- as written in B32  fmt 0.000
        values: B=0.00207093, C=0.03006337633, D=0.1637218845
[33] A="% coming from experience of violence" | E="%"
    B:D  =B8/B32*100%   <- as written in B33  fmt 0.00%
        values: B=0.5504773218, C=0.6319982092, D=0.254394824
[34] A="% coming from HIV" | E="%"
    B:D  =B18/B32*100%   <- as written in B34  fmt 0.00%
        values: B=0.4495226782, C=0.3468145389, D=0.7391858476
[35] A="% coming from unintended pregnany" | E="%"
    B:D  =B31/B32*100%   <- as written in B35  fmt 0.00%
        values: B=0, C=0.0211872519, D=0.006419328381
[37] A="Mental health: Direct impact (to woman)"
[38] A="Direct experience of IPV, per year" | E="WELLBY" | F="Subjective estimate" | G="subjective estimate, but using the datapoint that one year's worth of anxiety is associated with WELLBY cost of 0.9 (Happines Research Institute; WALY report)"
    B:C  entered values: B=0.1, C=0.5  fmt 0.000
    D  entered values: D=1
[39] A="Effect from increased risk of mental health condiiton in later life" | E="WELLBY" | F="Subjective estimate (but best guess is from a BOTEC; see appendix of report)"
    B:C  entered values: B=0.015, C=0.046  fmt 0.000
    D  =0.046*3   <- as written in D39
        values: D=0.138
[40] A="Total mental health impact to victim" | E="WELLBY"
    B:D  =B38+B39   <- as written in B40  fmt 0.000
        values: B=0.115, C=0.546, D=1.138
[42] A="Economic: healthcare and legal costs"
[43] A="Days of work missed" | E="No. days work" | F="See report (average of three studies; Merino et al. 2019, Tolman and Wang, 2005, Peterson et al. 2018)" | G="Taken from CE's CEA"
    B:C  entered values: B=11.3, C=11.3  fmt 0.0
    D  entered values: D=11.3
[44] A="Internal validity adjustment" | E="%"
    B:D  entered values: B=0.2, C=0.4, D=1  fmt 0%
[45] A="Adjusted days of work missed" | E="No. days work"
    B:D  =B44*B43   <- as written in B45  fmt 0.000
        values: B=2.26, C=4.52, D=11.3
[46] A="Proportion of working year missed" | E="Proportion"
    B:D  =B45/260   <- as written in B46  fmt 0.000
        values: B=0.008692307692, C=0.01738461538, D=0.04346153846
[47] A="Converted to income doublings" | E="Income doublings"
    B:D  =B46/200%   <- as written in B47  fmt 0.000
        values: B=0.004346153846, C=0.008692307692, D=0.02173076923
[48] A="Costs of healthcare and legal, etc" | E="Income doublings" | F="European Institute for Gender Equality thinks these impacts are of a similar magnitude to lost productivity"
    B:D  =B47   <- as written in B48  fmt 0.000
        values: B=0.004346153846, C=0.008692307692, D=0.02173076923
[49] A="Total economic impacts to woman, per year of VAWG" | E="Income doublings"
    B:D  =B47+B48   <- as written in B49  fmt 0.000
        values: B=0.008692307692, C=0.01738461538, D=0.04346153846
[51] A="Spillover benefits (to children)"
[52] A="Average no. of children in household" | E="No." | F="Estimated from HLI's assessment of household size for GiveDirectly/ StrongMinds (see Appendix B)" | G="From GiveDirectly studies (average household size in Uganda), see HLI cash transfer work"
    B:C  entered values: B=3, C=3  fmt 0.000
    D  entered values: D=3
[53] A="% of IPV where IPV occurs in front of children" | E="%" | F="Subjective estimate, could not find data" | G="some VAWG won't occur within household"
    B:D  entered values: B=0.1, C=0.4, D=0.8  fmt 0%
[54] A="No. children affected per woman experiencing IPV" | E="No."
    B:D  =B52*B53   <- as written in B54  fmt 0.000
        values: B=0.3, C=1.2, D=2.4
[55] A="Average no. of years a child would observe IPV" | E="years" | F="Subjective estimate, could not find data. I use this value to estimate the per year impact of witnessing DV (so lower estimate here provides higher impact per year of preventing VAWG)" | G="To convert between 'effect of having ever witnessed VAWG' and 'effect of having witnessed VAWG for 1 year', I divide impacts by likely number of years that a child witnessed VAWG"
    B:C  entered values: B=14, C=5  fmt 0
    D  entered values: D=3
[57] A="Direct experience of living in house where IPV occurs"
[58] A="% of WELLBY effect that children experience" | E="%" | F="Subjective estimate" | G="Super rough and could be improved- I am assuming that children experience 10% of the WELLBY effect that the woman (direct recipient) does. This could be an underestimate, since children (if they do get depression) may suffer from it longer."
    B:D  entered values: B=0.05, C=0.3, D=0.9  fmt 0%
[59] A="Total WELLBY effect through children" | E="WELLBYs"
    B:D  =B38*B54*B58   <- as written in B59  fmt 0.000
        values: B=0.0015, C=0.18, D=2.16
[60] A="Total direct mental health burden from one year affected by VAWG to children" | E="WELLBYs"
    B:D  =B59   <- as written in B60  fmt 0.000
        values: B=0.0015, C=0.18, D=2.16
[62] A="Longterm impacts on wellbeing, through early life stress exposure"
[63] A="Fewer children with complete mental health" | E="percentage point" | F="Fuller-Thomson et al. 2023"
    B:C  entered values: B=13, C=13  fmt 0
    D  entered values: D=13
[64] A="Adjustment: internal validity" | E="%" | F="Subjective estimate"
    B:D  entered values: B=0.3, C=0.5, D=0.9  fmt 0%
[65] A="Adjustment: external validity" | E="%" | F="Subjective estimate"
    B:D  entered values: B=0.5, C=0.8, D=0.9  fmt 0%
[66] A="Adjusted 'fewer childern with complete mental health'" | E="percentage point"
    B:D  =B63*B64*B65   <- as written in B66  fmt 0.000
        values: B=1.95, C=5.2, D=10.53
[67] A="WELLBY difference complete vs non-complete mental health" | E="WELLBY" | F="Best guess estimate is the WELLBY impact of having anxiety or depression (took average) from HRI's WALY report; see pg 50 and 51"
    B:C  entered values: B=0.5, C=1.13  fmt 0.000
    D  entered values: D=2
[68] A="Expected WELLBY impact per child" | E="WELLBY" | F="would also love a maths sanity-check here"
    B:D  =B67*(B66/100)   <- as written in B68  fmt 0.000
        values: B=0.00975, C=0.05876, D=0.2106
[69] A="Expected WELLBY impact for all children of 1 woman who experiences IPV" | E="WELLBY"
    B:D  =B68*B54   <- as written in B69  fmt 0.000
        values: B=0.002925, C=0.070512, D=0.50544
[70] A="Total impact per year that childen witness IPV, through longterm effects upon wellbeing" | E="WELLBYs"
    B:D  =B69/B55   <- as written in B70  fmt 0.000
        values: B=0.0002089285714, C=0.0141024, D=0.16848
[71] A="Length of impact" | E="years" | F="Standard length of time we use for longterm impacts for early-growth interventions (e.g. deworming and education)"
    B:C  entered values: B=40, C=40  fmt 0
    D  entered values: D=40
[72] A="Discount rate" | F="Standard discount we use for future benefits"
    B:C  entered values: B=0.04, C=0.04  fmt 0.000
    D  entered values: D=0.04
[73] A="Total impact through longterm effects upon wellbeing for all children" | E="WELLBYs" | F="would also also love a maths sanity-check here"
    B:D  =pv(B72,B71,-B70,0,1)   <- as written in B73  fmt 0.000
        values: B=0.004300687011, C=0.290290639, D=3.468074006
[75] A="Impact through increased risk of becoming a victim of IPV in adulthood"
[76] A="Study estimate: odds ratio for experiencing IPV as an adult" | E="relative risk ratio" | F="Menard et al. 2014"
    B:C  entered values: B=1.29, C=1.29  fmt 0.00
    D  entered values: D=1.29
[77] A="Study estimate: Increased risk of experiencing IPV"
    B:D  =B76-1   <- as written in B77  fmt 0%
        values: B=0.29, C=0.29, D=0.29
[78] A="Adjustment: questionable causality" | F="Subjective estimate"
    B:D  entered values: B=0, C=0.5, D=1  fmt 0%
[79] A="Adjustment: internal validity" | F="Subjective estimate"
    B:D  entered values: B=0, C=0.5, D=0.8  fmt 0%
[80] A="Adjusted estimate of increased chance of experiencing IPV" | F="Subjective estimate"
    B:D  =B78*B79*B77   <- as written in B80  fmt 0.00%
        values: B=0, C=0.0725, D=0.232
[81] A="Baseline chance of experiencing IPV as an adult, using past year prevalence of physcial or sexual IPV" | E="%" | F="Sardinha et al. 2022" | G="Averaged eastern SSA and central SSA, on basis that we would prioritse regions with high rates of IPV"
    B:D  entered values: B=0.14, C=0.28, D=0.32  fmt 0%
[82] A="Increased risk attributable to witnessing VAWG" | E="%"
    B:D  =B81*B80   <- as written in B82  fmt 0.000
        values: B=0, C=0.0203, D=0.07424
[83] A="Total impact of VAWG as adult" | E="WELLBY-equivalents"
    B:D  =(B32*3.82)+B40+(B49*1.9)   <- as written in B83  fmt 0.000
        values: B=0.1394263372, C=0.6938728668, D=1.845994522
[84] A="Number of generations within 40 year span" | E="No. generations" | F="Subjective estimate that average age maternal age at birth is 28"
    B  =40/30   <- as written in B84  (pattern 1 of 3 in this row)  fmt 0.000
        values: B=1.333333333
    C  =40/28   <- as written in C84  (pattern 2 of 3 in this row)  fmt 0.000
        values: C=1.428571429
    D  =40/26   <- as written in D84  (pattern 3 of 3 in this row)  fmt 0.000
        values: D=1.538461538
[85] A="Discount rate" | E="Rate"
    B:C  entered values: B=0.04, C=0.04  fmt 0.000
    D  entered values: D=0.04
[86] A="Chance that child will experience increased risk of being a victim rather than a perpetrator" | E="%" | F="on the basis that being victim or perpetrator seems mutually exclusive (at least, most of the time) and i am including both aspects- to avoid double counting" | G="Very simplistically I assume that half the children will expeircne increased risk of being a perpetrator, while half will experience increased risk of being a victim"
    B:D  entered values: B=0.5, C=0.5, D=0.5  fmt 0%
[87] A="Total impact through increasing risk of IPV to one child" | E="WELLBYs"
    B:D  =pv(B85,B84,-B83,0,1)   <- as written in B87  fmt 0.000
        values: B=0.1846997529, C=0.9830165615, D=2.81040687
[88] A="Impact for total children exposed" | E="WELLBYs"
    B:D  =B87*B54*B86   <- as written in B88  fmt 0.000
        values: B=0.02770496294, C=0.5898099369, D=3.372488244
[89] A="Impact for all children, through increased risk of being a victim of IPV in adulthood due to one year of IPV exposure" | E="WELLBYs"
    B:D  =B88/B55*B82   <- as written in B89  fmt 0.000
        values: B=0, C=0.002394628344, D=0.0834578424
[91] A="Impact through increased risk of being a perpetrator of IPV in adulthood"
[92] A="Study estimate: relative risk of becoming an IPV perpetrator" | E="relative risk ratio" | F="Roberts et al. 2010"
    B:D  entered values: B=1.6, C=1.6, D=1.6  fmt 0.000
[93] A="Study estimate: increased risk of perpetrating IPV" | E="%"
    B:D  =B92-1   <- as written in B93  fmt 0.00%
        values: B=0.6, C=0.6, D=0.6
[94] A="Adjustment: questionable causality" | E="%"
    B:D  entered values: B=0, C=0.4, D=1  fmt 0.00%
[95] A="Adjustment: internal validity" | E="%"
    B:D  entered values: B=0.2, C=0.5, D=0.8  fmt 0.00%
[96] A="Adjusted estimate of perpetrating IPV" | E="%"
    B:D  =B95*B94*B93   <- as written in B96  fmt 0.00%
        values: B=0, C=0.12, D=0.48
[97] A="Baseline chance of perptrating IPV as an adult" | E="%"
    B:D  =0.5*0.3*0.5   <- as written in B97  fmt 0.00%
        values: B=0.075, C=0.075, D=0.075
[98] A="Risk of becoming perptrator due to witnessing VAWG" | E="%"
    B:D  =B96*B97   <- as written in B98  fmt 0.00%
        values: B=0, C=0.009, D=0.036
[99] A="Total impact of VAWG as an adult" | E="WELLBY-equivalents" | F="total DALYs impact x 41.4 (current daly conversion to wellbys) + wellby impact +total economic impacy x 1.9 (income doubling to wellby conservsion_"
    B:D  =(B32*3.82)+B40+(B49*1.9)   <- as written in B99  fmt 0.000
        values: B=0.1394263372, C=0.6938728668, D=1.845994522
[100] A="Number of generations within 40 year span" | E="No. generations" | F="Subjective estimate that average age maternal age at birth is 28"
    B  =40/30   <- as written in B100  (pattern 1 of 3 in this row)  fmt 0.000
        values: B=1.333333333
    C  =40/28   <- as written in C100  (pattern 2 of 3 in this row)  fmt 0.000
        values: C=1.428571429
    D  =40/26   <- as written in D100  (pattern 3 of 3 in this row)  fmt 0.000
        values: D=1.538461538
[101] A="Discount rate" | E="rate" | F="Standard discount we use for future benefits"
    B:D  entered values: B=0.04, C=0.04, D=0.04  fmt 0.000
[102] A="Chance that child will experience increased risk of being a perpetraor rather than a victim" | E="%" | F="on the basis that being victim or perpetrator seems mutually exclusive (at least, most of the time) and i am including both aspects- to avoid double counting" | G="Very simplistically I assume that half the children will expeircne increased risk of being a perpetrator, while half will experience increased risk of being a victim"
    B:D  entered values: B=0.5, C=0.5, D=0.5  fmt 0%
[103] A="Total impact if child becomes IPV perpetrator" | E="WELLBY"
    B:D  =PV(B101,B100,-B99,0,1)   <- as written in B103  fmt 0.000
        values: B=0.1846997529, C=0.9830165615, D=2.81040687
[104] A="Total impact if child becomes perpetrator, per woman who experiences IPV" | E="WELLBY"
    B:D  =B103*B54*B102   <- as written in B104  fmt 0.000
        values: B=0.02770496294, C=0.5898099369, D=3.372488244
[105] A="Total impact if child becomes perpetrator, per year of witnessing IPV" | E="WELLBY"
    B:D  =B104/B55   <- as written in B105  fmt 0.000
        values: B=0.001978925924, C=0.1179619874, D=1.124162748
[106] A="Impact attributable through witnessing VAWG" | E="WELLBY"
    B:D  =B105*B98   <- as written in B106  fmt 0.000
        values: B=0, C=0.001061657886, D=0.04046985892
[108] A="Impact through IQ losses"
[109] A="Study estimate: IQ loss through IPV exposure" | E="IQ points" | F="Abel et al. 2019"
    B:C  entered values: B=2.8, C=2.8  fmt 0.0
    D  entered values: D=2.8
[110] A="Adjustment: internal validity" | E="%"
    B:D  entered values: B=0.2, C=0.5, D=0.9  fmt 0%
[111] A="Adjusted estimate" | E="IQ points"
    B:D  =B109*B110   <- as written in B111  fmt 0.00
        values: B=0.56, C=1.4, D=2.52
[112] A="No. of children who experience IQ loss per woman abused" | E="No. chuidren"
    B:D  =B52*B53   <- as written in B112  fmt 0.0
        values: B=0.3, C=1.2, D=2.4
[113] A="IQ-income relationship" | E="No." | F="Standard value that we use for interventions for IQ and later life income (e.g. lead interventions)"
    B:D  entered values: B=0.0067, C=0.0067, D=0.0067  fmt 0.000
[114] A="% income loss from witnessing IPV for one child" | E="%"
    B:D  =B111*B113   <- as written in B114  fmt 0.00%
        values: B=0.003752, C=0.00938, D=0.016884
[115] A="Ln(income) lost each year, for average child who witnessed IPV" | E="ln(income)"
    B:D  =LN(1+B114)   <- as written in B115  fmt 0.000
        values: B=0.003744978805, C=0.009336280977, D=0.0167430496
[116] A="Discount rate" | E="rate"
    B:C  entered values: B=0.04, C=0.04  fmt 0.000
    D  entered values: D=0.04
[117] A="Duration benefits" | E="years"
    B:C  entered values: B=40, C=40  fmt 0.000
    D  entered values: D=40
[118] A="Present value lifetime ln(Income) cost from witnessing IPV for 1 child" | E="ln(income)"
    B:D  =pv(B116,B117,-B115/(1+B116)^10,,1)   <- as written in B118  fmt 0.000
        values: B=0.05207820102, C=0.129831634, D=0.2328311983
[119] A="Present value income doublings lost from witnessing IPV for one child" | E="income doublings"
    B:D  =B118/LN(2)   <- as written in B119  fmt 0.000
        values: B=0.07513296235, C=0.1873074545, D=0.3359044151
[120] A="Present value income doublings lost from witnessing IPV per women abused" | E="income doublings"
    B:D  =B119*B112   <- as written in B120  fmt 0.000
        values: B=0.02253988871, C=0.2247689454, D=0.8061705963
[121] A="Present value income doublings lost from witnessing IPV per woman abused, per year" | E="income doublings"
    B:D  =B120/B55   <- as written in B121  fmt 0.000
        values: B=0.00160999205, C=0.04495378908, D=0.2687235321
[123] A="Total burden in WELLBY-equivalents"
[124] A="Economic" | E="WELLBY-equivalents" | F="https://docs.google.com/document/d/1cL9m1h6Mb_BMqYUY_fdW2jU-JiKuKh67Idh5-P282w4/edit#heading=h.lpgvtmkb0c6u" | G="1.9 is the conversion between income doublings and WELLBYs"
    B:D  =(B49+B121)*1.9   <- as written in B124  fmt 0.000
        values: B=0.01957436951, C=0.1184429685, D=0.593151634
[125] A="Mental health" | E="WELLBYs"
    B:D  =B40+B60+B73+B89+B106   <- as written in B125  fmt 0.000
        values: B=0.120800687, C=1.019746925, D=6.890001707
[126] A="Physical health" | E="WELLBY-equivalents" | F="https://docs.google.com/document/d/1cL9m1h6Mb_BMqYUY_fdW2jU-JiKuKh67Idh5-P282w4/edit#heading=h.lpgvtmkb0c6u" | G="3.82 is the conversion between DALYs and WELLBYs"
    B:D  =B32*3.82   <- as written in B126  fmt 0.000
        values: B=0.0079109526, C=0.1148420976, D=0.6254175989
[127] A="Total burden of a year VAWG in WELLBY-equivalents" | E="WELLBY-equivalents"
    B:D  =sum(B124:B126)   <- as written in B127  fmt 0.000
        values: B=0.1482860091, C=1.253031991, D=8.10857094
[129] A="Implications and sanity checks"
[130] A="Impacts to victim"
[131] A="Economic" | E="WELLBY-equivalents"
    B,D  =B49*1.9   <- as written in B131  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.01651538462, D=0.08257692308
    C  =C49   <- as written in C131  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.01738461538
[132] A="Mental health" | E="WELLBY-equivalents"
    B:D  =B40   <- as written in B132  fmt 0.000
        values: B=0.115, C=0.546, D=1.138
[133] A="Physical health" | E="WELLBY-equivalents"
    B:D  =B32*3.82   <- as written in B133  fmt 0.000
        values: B=0.0079109526, C=0.1148420976, D=0.6254175989
[134] A="Total burden to victim in WELLBY-equivalents" | E="WELLBY-equivalents"
    B:D  =sum(B131:B133)   <- as written in B134  fmt 0.000
        values: B=0.1394263372, C=0.678226713, D=1.845994522
[136] A="Impacts through children"
[137] A="Economic" | E="WELLBY-equivalents"
    B:D  =B121*1.9   <- as written in B137  fmt 0.000
        values: B=0.003058984896, C=0.08541219926, D=0.510574711
[138] A="Mental health" | E="WELLBY-equivalents"
    B:D  =B60+B73+B89+B106   <- as written in B138  fmt 0.000
        values: B=0.005800687011, C=0.4737469252, D=5.752001707
[139] A="Total burden in WELLBY-equivalents" | E="WELLBY-equivalents"
    B:D  =SUM(B137:B138)   <- as written in B139  fmt 0.000
        values: B=0.008859671907, C=0.5591591245, D=6.262576418
[140] A="Checksum" | E="WELLBY-equivalents"
    B:D  =B139+B134   <- as written in B140  fmt 0.000
        values: B=0.1482860091, C=1.237385837, D=8.10857094
[142] A="Total burden split by economic/ mental/ physical"
[143] A="% total burden from economic" | E="%"
    B:D  =B124/B125*100%   <- as written in B143  fmt 0.00%
        values: B=0.1620385612, C=0.1161493755, D=0.08608874994
[144] A="% total burden from mental health" | E="%"
    B:D  =B125/B127*100%   <- as written in B144  fmt 0.00%
        values: B=0.8146465585, C=0.8138235355, D=0.8497183731
[145] A="% total burden from physical health impacts" | E="%"
    B:D  =B126/B127*100%   <- as written in B145  fmt 0.00%
        values: B=0.05334928526, C=0.09165136913, D=0.0771304344
[147] A="Total burden split by direct victim/ children"
[148] A="% total burden through children" | E="%"
    B:D  =B139/B127*100%   <- as written in B148  fmt 0.00%
        values: B=0.05974718693, C=0.4462448911, D=0.7723403377
[149] A="% total burden through direct victim" | E="%"
    B:D  =B134/B127*100%   <- as written in B149  fmt 0.00%
        values: B=0.9402528131, C=0.5412684733, D=0.2276596623
[151] A="For children"
[152] A="Impact through IQ loss" | E="WELLBY-equivalents"
    B:D  =0.056*1.9   <- as written in B152  fmt 0.000
        values: B=0.1064, C=0.1064, D=0.1064
[153] A="Impact through risk of becoming victim/ perp" | E="WELLBY"
    B:D  =B106+B89   <- as written in B153  fmt 0.000
        values: B=0, C=0.00345628623, D=0.1239277013
[154] A="Impact through longterm effects chronic stress" | E="WELLBY"
    B:D  =B89   <- as written in B154  fmt 0.000
        values: B=0, C=0.002394628344, D=0.0834578424
[155] A="impact through direct experience" | E="WELLBY"
    B:D  =B60   <- as written in B155  fmt 0.000
        values: B=0.0015, C=0.18, D=2.16
[157] A="% child impact through IQ loss" | E="%"
    B:D  =B152/sum(B152:B155)   <- as written in B157  fmt 0.00%
        values: B=0.9860982391, C=0.364070717, D=0.04301100403
[158] A="% child impact through increased risk victim/ perp" | E="%"
    B:D  =B153/sum(B152:B155)   <- as written in B158  fmt 0.00%
        values: B=0, C=0.01182643427, D=0.05009638028
[159] A="% child impact through longterm effects chronic stress" | E="%"
    B:D  =B154/sum(B152:B155)   <- as written in B159  fmt 0.00%
        values: B=0, C=0.008193741146, D=0.0337368947
[160] A="% child impact through direct experience" | E="%"
    B:D  =B155/sum(B152:B155)   <- as written in B160  fmt 0.00%
        values: B=0.01390176089, C=0.6159091076, D=0.873155721
[161] A="checksum" | E="%"
    B:D  =sum(B157:B160)   <- as written in B161  fmt 0.00%
        values: B=1, C=1, D=1
```
