# Sheet1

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
[6] A="Estimated length impacts mild injury (on average)" | E="years" | G="The disability weight inherently accounts impacts that are < 1 year (weight score would be lower), and I don't think that the impacts will last more than one year"
    B:D  entered values: B=1, C=1, D=1  fmt 0.000
[7] A="Estimated length impacts severe injury (on average)" | E="years" | F="Subjective estimate; see report" | G="For injuries that are severe enough to cause lasting impact (e.g. an injury that leads to chronic back pain that lasts for a few years). Some severe impacts will not have impact > 1 year, some will have impacts for rest of lifetime"
    B:D  entered values: B=1, C=3, D=6  fmt 0.000
[8] A="Percentage violence that is mild" | E="%" | F="McClintock et al. 2022 (for best guess estimate)"
    B:D  entered values: B=0.9, C=0.66, D=0.45  fmt 0%
[9] A="Percentage violence that is severe" | E="%" | F="McClintock et al. 2022 (for best guess estimate)"
    B:D  entered values: B=0.01, C=0.33, D=0.55  fmt 0%
[10] A="Total DALY impact: experience of violence" | E="DALY"
    B:D  =(B4*B6*B8)+(B5*B7*B9)   <- as written in B10  fmt 0.000
        values: B=0.00114, C=0.0561, D=0.28035
[12] A="HIV risk"
[13] A="Relative risk HIV from IPV" | E="relative risk" | F="Li et al. 2014"
    B:D  entered values: B=1.22, C=1.22, D=1.22  fmt 0.000
[14] A="Internal validity adjustment"
    B:D  entered values: B=0.6, C=0.7, D=1  fmt 0%
[15] A="Adjusted relative risk HIV from IPV"
    B:D  =(B13-1)*B14   <- as written in B15  fmt 0%
        values: B=0.132, C=0.154, D=0.22
[16] A="Baseline HIV prevalence" | E="%" | F="https://data.worldbank.org/indicator/SH.DYN.AIDS.ZS?locations=KE (for best guess, I used Kenya as example)"
    B:D  entered values: B=0.01, C=0.04, D=0.13  fmt 0%
[17] A="Risk attributable to VAWG" | E="proportion"
    B:D  =B15*B16   <- as written in B17  fmt 0.000
        values: B=0.00132, C=0.00616, D=0.0286
[18] A="DALY burden HIV" | E="DALY" | F="https://www.healthdata.org/results/gbd_summaries/2019/intimate-partner-violence-level-2-riskand CE analysis" | G="https://docs.google.com/spreadsheets/d/1KFi1YrBzwXIgcs-Q_epufZKOWV2LgJ5PcrtBT0GyZHQ/edit#gid=902914931. I took this value direct from CE's spreadsheet, which links to GBD estimates"
    B:C  entered values: B=8.463, C=8.463  fmt 0.000
    D  entered values: D=8.463
[19] A="Total length of violent relationship" | E="years" | F="subjective estimate" | G="I assume (very simplistically) that HIV impacts scale linearly with length of time in relationship. So to find the effect of 1 year of VAWG, I divide the total risk by the relationship length (so shorter relationship = greater per year impact)"
    B:D  entered values: B=12, C=5, D=2  fmt 0
[20] A="Total per year DALY impact: HIV" | E="DALY"
    B:D  =B17*B18/B19   <- as written in B20  fmt 0.000
        values: B=0.00093093, C=0.010426416, D=0.1210209
[22] A="Unintended pregnancy risk"
[23] A="Increased risk of unintended pregnancy (study estimate)" | E="percentage points" | F="Gao et al 2008"
    B:C  entered values: B=13.6, C=13.6  fmt 0.0
    D  entered values: D=13.6
[24] A="Is it causal' discount" | E="%" | F="For this (and other impacts where causality is unclear), I assumed in the lower bound estimate that the effect was not causal. In the upper bound estimate, I assume that it is causal."
    B:D  entered values: B=0, C=0.5, D=1  fmt 0%
[25] A="Internal validity discount" | E="%" | F="Heavily discounted due to risk of confounds"
    B:D  entered values: B=0, C=0.5, D=0.3  fmt 0%
[26] A="Adjusted increased risk" | E="percentage points"
    B:D  =B23*B25*B24   <- as written in B26  fmt 0.00
        values: B=0, C=3.4, D=4.08
[27] A="Fertility rate Africa" | E="children" | F="https://data.worldbank.org/indicator/SP.DYN.TFRT.IN?locations=ZG"
    B:C  entered values: B=4.6, C=4.6  fmt 0.0
    D  entered values: D=4.6
[28] A="No. of years a woman is in relationship over lifetime" | E="years" | G="subjective estimate, but using data point that average life expectancy for a woman in Uganda is 65"
    B:C  entered values: B=60, C=55  fmt 0
    D  entered values: D=40
[29] A="Implied average births per relationship-year" | E="births/year"
    B:D  =B27/B28   <- as written in B29  fmt 0.000
        values: B=0.07666666667, C=0.08363636364, D=0.115
[30] A="Unintended births due to VAWG per year, per woman" | E="unintended births/ year"
    B:D  =B29*(B26/100)   <- as written in B30  fmt 0.000
        values: B=0, C=0.002843636364, D=0.004692
[31] A="Maternal mortality ratio, Africa" | E="ratio" | F="https://data.worldbank.org/indicator/SH.STA.MMRT?locations=ZG"
    B:D  entered values: B=0.00545, C=0.00545, D=0.00545  fmt 0.000
[32] A="Deaths due to unintended births from VAWG, per year and per woman" | E="deaths/year/woman"
    B:D  =B31*B30   <- as written in B32  fmt 0.000
        values: B=0, C=1.549781818e-05, D=2.55714e-05
[33] A="Total DALY impact: maternal mortality through unintended pregancy" | E="DALY" | G="Under FP's moral weights, 1 adult death = 41.1 DALY-equivalents"
    B:D  =B32*41.1   <- as written in B33  fmt 0.000
        values: B=0, C=0.0006369603273, D=0.00105098454
[34] A="Total physIcal health burden" | E="DALY"
    B:D  =B20+B10+B33   <- as written in B34  fmt 0.000
        values: B=0.00207093, C=0.06716337633, D=0.4024218845
[35] A="% coming from experience of violence" | E="%"
    B:D  =B10/B34*100%   <- as written in B35  fmt 0.00%
        values: B=0.5504773218, C=0.8352766503, D=0.6966569433
[36] A="% coming from HIV" | E="%"
    B:D  =B20/B34*100%   <- as written in B36  fmt 0.00%
        values: B=0.4495226782, C=0.1552396048, D=0.3007314081
[37] A="% coming from unintended pregnany" | E="%"
    B:D  =B33/B34*100%   <- as written in B37  fmt 0.00%
        values: B=0, C=0.009483744893, D=0.002611648572
[39] A="Mental health: Direct impact (to woman)"
[40] A="Direct experience of IPV, per year" | E="WELLBY" | F="Subjective estimate" | G="subjective estimate, but using the datapoint that one year's worth of anxiety is associated with WELLBY cost of 0.9 (Happines Research Institute; WALY report)"
    B:C  entered values: B=0.1, C=0.5  fmt 0.000
    D  entered values: D=1
[41] A="Effect from increased risk of mental health condiiton in later life" | E="WELLBY" | F="Subjective estimate (but best guess is from a BOTEC; see appendix of report)"
    B:C  entered values: B=0.015, C=0.046  fmt 0.000
    D  =0.046*3   <- as written in D41
        values: D=0.138
[42] A="Total mental health impact to victim" | E="WELLBY"
    B:D  =B40+B41   <- as written in B42  fmt 0.000
        values: B=0.115, C=0.546, D=1.138
[44] A="Economic: healthcare and legal costs"
[45] A="Days of work missed" | E="No. days work" | F="See report (average of three studies; Merino et al. 2019, Tolman and Wang, 2005, Peterson et al. 2018)" | G="Taken from CE's CEA"
    B:C  entered values: B=11.3, C=11.3  fmt 0.0
    D  entered values: D=11.3
[46] A="Internal validity adjustment" | E="%"
    B:D  entered values: B=0.2, C=0.4, D=1  fmt 0%
[47] A="Adjusted days of work missed" | E="No. days work"
    B:D  =B46*B45   <- as written in B47  fmt 0.000
        values: B=2.26, C=4.52, D=11.3
[48] A="Proportion of working year missed" | E="Proportion"
    B:D  =B47/260   <- as written in B48  fmt 0.000
        values: B=0.008692307692, C=0.01738461538, D=0.04346153846
[49] A="Converted to income doublings" | E="Income doublings"
    B:D  =B48/200%   <- as written in B49  fmt 0.000
        values: B=0.004346153846, C=0.008692307692, D=0.02173076923
[50] A="Costs of healthcare and legal, etc" | E="Income doublings" | F="European Institute for Gender Equality thinks these impacts are of a similar magnitude to lost productivity"
    B:D  =B49   <- as written in B50  fmt 0.000
        values: B=0.004346153846, C=0.008692307692, D=0.02173076923
[51] A="Total economic impacts to woman, per year of VAWG" | E="Income doublings"
    B:D  =B49+B50   <- as written in B51  fmt 0.000
        values: B=0.008692307692, C=0.01738461538, D=0.04346153846
[53] A="Spillover impacts (to children)"
[54] A="Average no. of children in household" | E="No." | F="I assume a total average fertility rate of ~5, multiplied by 15 years (since I assume that children < 15 are most affected by IPV), then divided by 55 total years (my estimate of the total length of time that a woman might be in a relationship)."
    B  entered values: B=1  fmt 0.000
    C  =5*15/55   <- as written in C54  fmt 0.000
        values: C=1.363636364
    D  entered values: D=3
[55] A="% of IPV where IPV occurs in front of children" | E="%" | F="Subjective estimate, could not find data" | G="some VAWG won't occur within household"
    B:D  entered values: B=0.1, C=0.6, D=0.9  fmt 0%
[56] A="No. children affected per woman experiencing IPV" | E="No."
    B:D  =B54*B55   <- as written in B56  fmt 0.000
        values: B=0.1, C=0.8181818182, D=2.7
[57] A="Average no. of years a child would observe IPV" | E="years" | F="Subjective estimate, could not find data. I use this value to estimate the per year impact of witnessing DV (so lower estimate here provides higher impact per year of preventing VAWG)" | G="To convert between 'effect of having ever witnessed VAWG' and 'effect of having witnessed VAWG for 1 year', I divide impacts by likely number of years that a child witnessed VAWG"
    B:C  entered values: B=14, C=5  fmt 0
    D  entered values: D=3
[59] A="Direct experience of living in house where IPV occurs"
[60] A="% of WELLBY effect that children experience" | E="%" | F="Subjective estimate" | G="Super rough and could be improved- I am assuming that children experience 10% of the WELLBY effect that the woman (direct recipient) does. This could be an underestimate, since children (if they do get depression) may suffer from it longer."
    B:D  entered values: B=0.05, C=0.3, D=0.9  fmt 0%
[61] A="Total WELLBY effect through children" | E="WELLBYs"
    B:D  =B40*B56*B60   <- as written in B61  fmt 0.000
        values: B=0.0005, C=0.1227272727, D=2.43
[62] A="Total direct mental health burden from one year affected by VAWG to children" | E="WELLBYs"
    B:D  =B61   <- as written in B62  fmt 0.000
        values: B=0.0005, C=0.1227272727, D=2.43
[64] A="Longterm impacts on wellbeing, through early life stress exposure"
[65] A="Fewer children with complete mental health" | E="percentage point" | F="Fuller-Thomson et al. 2023"
    B:C  entered values: B=13, C=13  fmt 0
    D  entered values: D=13
[66] A="Adjustment: internal validity" | E="%" | F="Subjective estimate"
    B:D  entered values: B=0.3, C=0.5, D=0.9  fmt 0%
[67] A="Adjustment: external validity" | E="%" | F="Subjective estimate"
    B:D  entered values: B=0.5, C=0.8, D=0.9  fmt 0%
[68] A="Adjusted 'fewer childern with complete mental health'" | E="percentage point"
    B:D  =B65*B66*B67   <- as written in B68  fmt 0.000
        values: B=1.95, C=5.2, D=10.53
[69] A="WELLBY difference complete vs non-complete mental health" | E="WELLBY" | F="Best guess estimate is the WELLBY impact of having anxiety or depression (took average) from HRI's WALY report; see pg 50 and 51"
    B:C  entered values: B=0.5, C=1.13  fmt 0.000
    D  entered values: D=2
[70] A="Expected WELLBY impact per child" | E="WELLBY"
    B:D  =B69*(B68/100)   <- as written in B70  fmt 0.000
        values: B=0.00975, C=0.05876, D=0.2106
[71] A="Expected WELLBY impact for all children of 1 woman who experiences IPV" | E="WELLBY"
    B:D  =B70*B56   <- as written in B71  fmt 0.000
        values: B=0.000975, C=0.04807636364, D=0.56862
[72] A="Total impact per year that childen witness IPV, through longterm effects upon wellbeing" | E="WELLBYs"
    B:D  =B71/B57   <- as written in B72  fmt 0.000
        values: B=6.964285714e-05, C=0.009615272727, D=0.18954
[73] A="Length of impact" | E="years" | F="Standard length of time we use for longterm impacts for early-growth interventions (e.g. deworming and education)"
    B:C  entered values: B=40, C=40  fmt 0
    D  entered values: D=40
[74] A="Discount rate" | F="Standard discount we use for future benefits"
    B:C  entered values: B=0.04, C=0.04  fmt 0.000
    D  entered values: D=0.04
[75] A="Total impact through longterm effects upon wellbeing for all children" | E="WELLBYs"
    B:D  =pv(B74,B73,-B72,0,1)   <- as written in B75  fmt 0.000
        values: B=0.001433562337, C=0.1979254357, D=3.901583256
[77] A="Impact through IQ losses"
[78] A="Study estimate: IQ loss through IPV exposure" | E="IQ points" | F="Abel et al. 2019"
    B:C  entered values: B=2.8, C=2.8  fmt 0.0
    D  entered values: D=2.8
[79] A="Adjustment: internal validity" | E="%"
    B:D  entered values: B=0.2, C=0.5, D=0.9  fmt 0%
[80] A="Adjusted estimate" | E="IQ points"
    B:D  =B78*B79   <- as written in B80  fmt 0.00
        values: B=0.56, C=1.4, D=2.52
[81] A="No. of children who experience IQ loss per woman abused" | E="No. chuidren"
    B:D  =B54*B55   <- as written in B81  fmt 0.0
        values: B=0.1, C=0.8181818182, D=2.7
[82] A="IQ-income relationship" | E="No." | F="Standard value that we use for interventions for IQ and later life income (e.g. lead interventions)"
    B:D  entered values: B=0.0067, C=0.0067, D=0.0067  fmt 0.000
[83] A="% income loss from witnessing IPV for one child" | E="%"
    B:D  =B80*B82   <- as written in B83  fmt 0.00%
        values: B=0.003752, C=0.00938, D=0.016884
[84] A="Ln(income) lost each year, for average child who witnessed IPV" | E="ln(income)"
    B:D  =LN(1+B83)   <- as written in B84  fmt 0.000
        values: B=0.003744978805, C=0.009336280977, D=0.0167430496
[85] A="Discount rate" | E="rate"
    B:C  entered values: B=0.04, C=0.04  fmt 0.000
    D  entered values: D=0.04
[86] A="Duration benefits" | E="years"
    B:C  entered values: B=40, C=40  fmt 0.000
    D  entered values: D=40
[87] A="Present value lifetime ln(Income) cost from witnessing IPV for 1 child" | E="ln(income)"
    B:D  =pv(B85,B86,-B84/(1+B85)^10,,1)   <- as written in B87  fmt 0.000
        values: B=0.05207820102, C=0.129831634, D=0.2328311983
[88] A="Present value income doublings lost from witnessing IPV for one child" | E="income doublings"
    B:D  =B87/LN(2)   <- as written in B88  fmt 0.000
        values: B=0.07513296235, C=0.1873074545, D=0.3359044151
[89] A="Present value income doublings lost from witnessing IPV per women abused" | E="income doublings"
    B:D  =B88*B81   <- as written in B89  fmt 0.000
        values: B=0.007513296235, C=0.1532515537, D=0.9069419208
[90] A="Present value income doublings lost from witnessing IPV per woman abused, per year" | E="income doublings"
    B:D  =B89/B57   <- as written in B90  fmt 0.000
        values: B=0.0005366640168, C=0.03065031074, D=0.3023139736
[92] A="Total burden in WELLBY-equivalents"
[93] A="Economic" | E="WELLBY-equivalents" | F="https://docs.google.com/document/d/1cL9m1h6Mb_BMqYUY_fdW2jU-JiKuKh67Idh5-P282w4/edit#heading=h.lpgvtmkb0c6u" | G="1.9 is the conversion between income doublings and WELLBYs under FP's moral weights"
    B:D  =(B51+B90)*1.9   <- as written in B93  fmt 0.000
        values: B=0.01753504625, C=0.09126635963, D=0.6569734729
[94] A="Mental health" | E="WELLBYs"
    B:D  =B42+B62+B75   <- as written in B94  fmt 0.000
        values: B=0.1169335623, C=0.8666527084, D=7.469583256
[95] A="Physical health" | E="WELLBY-equivalents" | F="https://docs.google.com/document/d/1cL9m1h6Mb_BMqYUY_fdW2jU-JiKuKh67Idh5-P282w4/edit#heading=h.lpgvtmkb0c6u" | G="3.82 is the conversion between DALYs and WELLBYs under FP's moral weights"
    B:D  =B34*3.82   <- as written in B95  fmt 0.000
        values: B=0.0079109526, C=0.2565640976, D=1.537251599
[96] A="Total burden of a year VAWG in WELLBY-equivalents" | E="WELLBY-equivalents"
    B:D  =sum(B93:B95)   <- as written in B96  fmt 0.000
        values: B=0.1423795612, C=1.214483166, D=9.663808328
[98] A="Implications and sanity checks"
[99] A="Impacts to victim"
[100] A="Economic" | E="WELLBY-equivalents"
    B:D  =B51*1.9   <- as written in B100  fmt 0.000
        values: B=0.01651538462, C=0.03303076923, D=0.08257692308
[101] A="Mental health" | E="WELLBY-equivalents"
    B:D  =B42   <- as written in B101  fmt 0.000
        values: B=0.115, C=0.546, D=1.138
[102] A="Physical health" | E="WELLBY-equivalents"
    B:D  =B34*3.82   <- as written in B102  fmt 0.000
        values: B=0.0079109526, C=0.2565640976, D=1.537251599
[103] A="Total burden to victim in WELLBY-equivalents" | E="WELLBY-equivalents"
    B:D  =sum(B100:B102)   <- as written in B103  fmt 0.000
        values: B=0.1394263372, C=0.8355948668, D=2.757828522
[105] A="Impacts through children"
[106] A="Economic" | E="WELLBY-equivalents"
    B:D  =B90*1.9   <- as written in B106  fmt 0.000
        values: B=0.001019661632, C=0.0582355904, D=0.5743965498
[107] A="Mental health" | E="WELLBY-equivalents"
    B:D  =B62+B75   <- as written in B107  fmt 0.000
        values: B=0.001933562337, C=0.3206527084, D=6.331583256
[108] A="Total burden in WELLBY-equivalents" | E="WELLBY-equivalents"
    B:D  =SUM(B106:B107)   <- as written in B108  fmt 0.000
        values: B=0.002953223969, C=0.3788882988, D=6.905979806
[109] A="Checksum" | E="WELLBY-equivalents"
    B:D  =B108+B103   <- as written in B109  fmt 0.000
        values: B=0.1423795612, C=1.214483166, D=9.663808328
[111] A="Total burden split by economic/ mental/ physical"
[112] A="% total burden from economic" | E="%"
    B,D  =B93/B94*100%   <- as written in B112  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.1499573424, D=0.0879531629
    C  =C93/C96*100%   <- as written in C112  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.07514831182
[113] A="% total burden from mental health" | E="%"
    B:D  =B94/B96*100%   <- as written in B113  fmt 0.00%
        values: B=0.8212805361, C=0.7135979592, D=0.7729440613
[114] A="% total burden from physical health impacts" | E="%"
    B:D  =B95/B96*100%   <- as written in B114  fmt 0.00%
        values: B=0.05556241735, C=0.211253729, D=0.1590730638
[115] A="checksum"
    C  =sum(C112:C114)   <- as written in C115  fmt 0.00%
        values: C=1
[117] A="Total burden split by direct victim/ children"
[118] A="% total burden through children" | E="%"
    B:D  =B108/B96*100%   <- as written in B118  fmt 0.00%
        values: B=0.02074190947, C=0.3119749285, D=0.7146230111
[119] A="% total burden through direct victim" | E="%"
    B:D  =B103/B96*100%   <- as written in B119  fmt 0.00%
        values: B=0.9792580905, C=0.6880250715, D=0.2853769889
[120] A="checksum"
    C  =sum(C118:C119)   <- as written in C120  fmt 0.00%
        values: C=1
[122] A="For children"
[123] A="Impact through IQ loss" | E="WELLBY-equivalents"
    B:D  =0.056*1.9   <- as written in B123  fmt 0.000
        values: B=0.1064, C=0.1064, D=0.1064
[124] A="Impact through longterm effects chronic stress" | E="WELLBY"
    B:D  =B75   <- as written in B124  fmt 0.000
        values: B=0.001433562337, C=0.1979254357, D=3.901583256
[125] A="impact through direct experience" | E="WELLBY"
    B:D  =B62   <- as written in B125  fmt 0.000
        values: B=0.0005, C=0.1227272727, D=2.43
[127] A="% child impact through IQ loss" | E="%"
    B:D  =B123/sum(B123:B125)   <- as written in B127  fmt 0.00%
        values: B=0.98215177, C=0.2491495731, D=0.01652691468
[128] A="% child impact through longterm effects chronic stress" | E="%"
    B:D  =B124/sum(B123:B125)   <- as written in B128  fmt 0.00%
        values: B=0.01323285514, C=0.4634684005, D=0.6060256917
[129] A="% child impact through direct experience" | E="%"
    B:D  =B125/sum(B123:B125)   <- as written in B129  fmt 0.00%
        values: B=0.004615374859, C=0.2873820264, D=0.3774473936
[130] A="checksum" | E="%"
    B:D  =sum(B127:B129)   <- as written in B130  fmt 0.00%
        values: B=1, C=1, D=1
```
