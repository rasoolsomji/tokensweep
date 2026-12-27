# No_leverage_CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This version is unchanged from our main CEA because we assume no leveraging." | B:C="Bauchi, Nigeria" | D="Notes"
[2] A="Scenario" | B="Program costs during RCT period; 2024" | C="Program costs at scale; scaled up rotavirus vaccine coverage"
[3] A="Baseline"
[4] A="Total <5 population" | D="Adjusted GeoPoDe estimates."
    B:C  =Supplementary!$D$3   <- as written in B4  fmt #,##0
        values: B=1511420.4, C=1511420.4
[6] A="Under-5 ORS uptake"
[7] A="Share of children treated for diarrhea in counterfactual" | D="UNICEF 2021 MICS survey, Table TC.3.3, percentage of children with diarrhea who received any ORS in Bauchi, p. 213"
    B:C  entered values: B=0.4564839, C=0.4564839  fmt 0.0%
[8] A="Share of children not treated for diarrhea in counterfactual" | D="Calculation"
    B:C  =1-B7   <- as written in B8  fmt 0.00%
        values: B=0.5435161, C=0.5435161
[10] A="Share of children reached in Wagner et al. 2019" | D="Wagner et al. 2019, p. 13, Table 4 ("Free and convenient" column, "Received preemptive delivery" row, 60.5%)"
    B:C  entered values: B=0.605, C=0.605  fmt 0%
[11] A="Share of children targeted in RCT/program" | D="In ideal implementation, all households with children aged under 5 would receive ORS and zinc. We think this is unrealistic, so apply an adjustment for optimism below."
    B:C  entered values: B=1, C=1  fmt 0.0%
[12] A="Optimism adjustment" | D="We don't make any adjustment for a different share of children reached in this program compared with Wagner et al. 2019. We think it is plausible that a higher share of children could be reached in this program because the program is specifically focused on a one-time mass distribution of a single commodity, which could be easier to implement than repeat visits from community health workers. Howev…"
    B:C  =B10   <- as written in B12  fmt 0%
        values: B=0.605, C=0.605
[13] A="Share of children reached in RCT/program" | D="Calculation"
    B:C  =B11*B12   <- as written in B13  fmt 0%
        values: B=0.605, C=0.605
[15] A="Reduction in number of children not treated for diarrhea in intervention" | D="Findings from Wagner et al. 2019, comparing the 'free and convenient' group to the control" [note]
    B:C  =1-(((584-448)/584)/((597-335)/597))   <- as written in B15  fmt 0%
        values: B=0.4693610792, C=0.4693610792
[16] A="Adjustment for higher share of children reached" | D="Calculation"
    B:C  =B13/B10   <- as written in B16  fmt #,##0.00
        values: B=1, C=1
[17] A="Internal validity (ORS usage)" | D="See the "Effect of provision of commodities on ORS/zinc usage" section in our public report for details."
    B:C  entered values: B=0.8, C=0.8  fmt #,##0.00
[18] A="External validity (ORS usage)" | D="See the "Effect of provision of commodities on ORS/zinc usage" section in our public report for details."
    B:C  entered values: B=0.85, C=0.85  fmt #,##0.00
[20] A="Share of children not treated for diarrhea in intervention" | D="Calculation"
    B:C  =B8*(1-(B15*B16*B17*B18))   <- as written in B20  fmt 0.00%
        values: B=0.3700444938, C=0.3700444938
[21] A="Share of children treated for diarrhea in intervention" | D="Calculation"
    B:C  =1-B20   <- as written in B21  fmt 0.00%
        values: B=0.6299555062, C=0.6299555062
[23] A="Number of children treated for diarrhea in intervention" | D="Calculation"
    B:C  =B4*B21   <- as written in B23  fmt #,##0
        values: B=952127.6032, C=952127.6032
[24] A="Number of children treated for diarrhea in counterfactual" | D="Calculation"
    B:C  =B4*B7   <- as written in B24  fmt #,##0
        values: B=689939.0787, C=689939.0787
[25] A="Number of new children treated in intervention" | D="Calculation"
    B:C  =B23-B24   <- as written in B25  fmt #,##0
        values: B=262188.5244, C=262188.5244
[27] A="Costs"
[28] A="Total costs"
[29] A="Cost to NGO" | D="Budget for program implementation during RCT from CHAI email 24 October 2023. Rough possible budget for program implementation without RCT ($2,878,011) from CHAI email 25 October 2023, and budget for additional annual coverage survey ($50,000-100,000) from comments to GiveWell on 29 August 2023."
    B  =57741+525441+1899080+372339+1293214   <- as written in B29  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4147815
    C  =57741+370803+949540+206713+1293214+100000   <- as written in C29  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2978011
[30] A="Additional costs paid by government to scale up ORS/Zinc, as a % of core charity's costs" | D="Our understanding is that in this case, minimal costs would be paid by government (comments from CHAI 29 August 2023). This is because the program would fund training, supervision, salaries of distributors, and commodity procurement. Because possible government costs are marginal, we have set this value to 0%."
    B:C  entered values: B=0, C=0  fmt 0%
[31] A="Cost to government"
    B:C  =B29*B30   <- as written in B31  fmt "$"#,##0
        values: B=0, C=0
[32] A="Total cost of all support"
    B:C  =B31+B29   <- as written in B32  fmt "$"#,##0
        values: B=4147815, C=2978011
[34] A="Baseline"
[35] A="Total <5 population"
    B:C  =B4   <- as written in B35  fmt #,##0
        values: B=1511420.4, C=1511420.4
[36] A="Number of under-5 deaths related to diarrheal disease" | D="Average of GBD2019 and GBD2021 estimates. This is because there were large differences in cost-effectiveness depending on which data release we used, which we believe is unlikely to reflect the true state of diarrhea mortality rates in Bauchi."
    B:C  =Supplementary!$D$4   <- as written in B36  fmt #,##0
        values: B=9756, C=9756
[38] A="Impact of rotavirus vaccine"
[39] A="Share of <5 population vaccinated in routine immunization" | D="See cell notes in B39 and C39."
    B  =average(43%,C39)   <- as written in B39  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.52
    C  =43%+18%   <- as written in C39  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.61
[40] A="Share children of routinely immunized covered by rotavirus vaccine (introduced in late 2022)" | D="See cell notes in B40 and C40."
    B  =average(16/60, 28/60)   <- as written in B40  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3666666667
    C  =5/5   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
[41] A="Share of diarrhea caused by rotavirus in Nigeria" | D="Cohen et al. 2022, Supplementary table 3: https://gh.bmj.com/content/7/9/e009548#DC1; Pathogen-specific attributable fractions with 95% confidence intervals of diarrhoea hospitalizations by Global Pediatric Diarrhea Surveillance site in children less than 5 years of age, 2017-2018" [note]
    B:C  entered values: B=0.537, C=0.537  fmt 0.00%
[42] A="Rotavirus vaccine efficacy (2 doses)" | D="https://docs.google.com/spreadsheets/d/1otZFJSMM8yH5R6DkBIYmlsWy5T7VHsX_E7wDF7HSLaM/edit#gid=1176773164&range=B63" [note]
    B:C  entered values: B=0.46, C=0.46  fmt 0.00
[43] A="Adjustment for lower vaccine efficacy in Nigeria" | D="https://docs.google.com/spreadsheets/d/1otZFJSMM8yH5R6DkBIYmlsWy5T7VHsX_E7wDF7HSLaM/edit#gid=1176773164&range=B94" [note]
    B:C  entered values: B=0.81, C=0.81  fmt 0.00
[45] A="Number of under-5 deaths related to diarrheal disease, adjusted"
    B:C  =B36-(B36*B39*B40*B41*B42*B43)   <- as written in B45  fmt #,##0
        values: B=9383.810856, C=8565.25501
[47] A="Effective direct diarrhea mortality rate per 1,000 children aged under-5" | D="Calculation"
    B:C  =B45/B35*1000   <- as written in B47  fmt 0.0
        values: B=6.208604076, C=5.667023556
[48] A="# indirect deaths due to diarrhea averted for each direct diarrhea death averted" | D="As per SMC CEA (see cell note for more information)" [note]
    B  entered values: B=0.5  fmt #,##0.0
    C  entered values: C=0.5  fmt 0.0
[49] A="Total direct and indirect diarrhea mortality per 1,000 children aged under-5" | D="Calculation"
    B:C  =B47+(B47*B48)   <- as written in B49  fmt 0.0
        values: B=9.312906114, C=8.500535334
[50] A="Total direct and indirect diarrhea mortality per 1,000 children aged under-5 not receiving ORS with zinc" | D="Calculation"
    B:C  =B49/(B8+(B7*(1-B56)))   <- as written in B50  fmt 0.0
        values: B=12.78717027, C=11.67173719
[52] A="Diarrhea mortality benefits"
[53] A="Estimated diarrhea mortality reduction for under-5s covered by the intervention" | D=""We used the pooled effect size for diarrhoea mortality, as it was more conservative than the effect size for severe morbidity (treatment failure)...assuming a linear relationship between coverage and mortality reduction, at 100% coverage a 93% relative reduction in diarrhoea mortality would be expected (Figure 2)." Munos, Walker, and Black 2010, Pg i78."
    B:C  entered values: B=0.93, C=0.93  fmt 0%
[54] A="Internal validity adjustment (mortality reduction)" | D="Adjustment accounts for the non-randomized nature of the studies, and the limited available evidence."
    B:C  entered values: B=0.8, C=0.8  fmt 0%
[55] A="External validity adjustment (mortality reduction)" | D="Adjustment accounts for concerns about generalizability of estimate (due to limited trial locations and uncertainty about the importance of timing of ORS treatment)"
    B:C  entered values: B=0.8, C=0.8  fmt 0%
[56] A="Effective reduction in mortality from ORS coverage, after IV/EV adjustments" | D="Calculation"
    B:C  =B53*B54*B55   <- as written in B56  fmt 0%
        values: B=0.5952, C=0.5952
[58] A="Total diarrhea deaths (children aged under-5) in absence of program" | D="Calculation"
    B:C  =(B49/1000)*B4   <- as written in B58  fmt #,##0
        values: B=14075.71628, C=12847.88252
[59] A="Total diarrhea deaths (children aged under-5) in absence of program for marginal people treated" | D="Calculation"
    B:C  =B25*(B50/1000)   <- as written in B59  fmt #,##0
        values: B=3352.649304, C=3060.195552
[60] A="Total diarrhea deaths (children aged under-5) averted due to program" | D="Calculation"
    B:C  =B59*B56   <- as written in B60  fmt #,##0
        values: B=1995.496866, C=1821.428393
[62] A="Units of value"
[63] A="Value from death averted in children aged under-5 based on age distribution of diarrheal mortality" | D="Value based on the age distribution of deaths estimated"
    B:C  ='Moral weights'!$B$7   <- as written in B63  fmt #,##0
        values: B=112.6596725, C=112.6596725
[64] A="Total value from mortality averted" | D="Calculation"
    B:C  =B60*B63   <- as written in B64  fmt #,##0
        values: B=224812.0233, C=205201.5262
[66] A="NGO cost per life saved estimate" | D="Not used in calculations, for interpretation only"
    B:C  =B29/B60   <- as written in B66  fmt "$"#,##0
        values: B=2078.58758, C=1634.986592
[67] A="Initial cost-effectiveness estimate in multiples of cash transfers (NGO costs, mortality benefits only)" | D="Not used in calculations, for interpretation only"
    B:C  =(B64/B29)/(335/100000)   <- as written in B67  fmt #,##0.0
        values: B=16.17913689, C=20.56882494
[69] A="Development effects"
[70] A="Units of value from development effects from ORS/zinc usage, compared to SMC (before internal and external adjustments)" [note] | D="See cell note in A70"
    B:C  ='Development effects'!$E$10   <- as written in B70  fmt #,##0.00
        values: B=0.2209302326, C=0.2209302326
[71] A="Units of value from development effects per treatment-year of SMC, Nigeria" [note] | D="See cell note in A71"
    B:C  entered values: B=0.092067, C=0.092067  fmt #,##0.00
[72] A="Units of value from ORS/zinc usage per treatment-year (based on SMC U5 intervention)" [note] | D="Calculation"
    B:C  =B70*B71   <- as written in B72  fmt #,##0.00
        values: B=0.02034038372, C=0.02034038372
[73] A="Units of value from development effects generated by hypothetical donation" | D="Calculation"
    B:C  =B72*B25   <- as written in B73  fmt #,##0
        values: B=5333.015194, C=5333.015194
[75] A="Medical costs averted"
[76] A="Diarrheal diseases - DALYs per 100,000 under 5 children" | D="Average of GBD2019 and GBD2021 estimates. This is because there were large differences in cost-effectiveness depending on which data release we used, which we believe is unlikely to reflect the true state of diarrhea morbidity in Bauchi."
    B:C  =Supplementary!$D$5   <- as written in B76  fmt #,##0.0
        values: B=60900.03, C=60900.03
[77] A="Estimated morbidity reduction" | D="We proxy this with the reduction in mortality estimated, using the simplifying assumption that these are comparable"
    B:C  =B60/B58   <- as written in B77  fmt 0.00%
        values: B=0.1417687616, C=0.1417687616
[78] A="DALYs averted" | D="Calculation"
    B:C  =B76*B77*(B4/100000)   <- as written in B78  fmt #,##0.0
        values: B=130491.8331, C=130491.8331
[80] A="Units of value (costs averted) per DALY averted" | D="Based on GiveWell work here"
    B:C  entered values: B=0.43, C=0.43  fmt #,##0.00
[81] A="Subjective adjustment for units of value (costs averted) compared with malaria interventions" | D="We make a strict adjustment because ORS provision is a treatment rather than a preventive intervention, and our guess is that this means that fewer medical costs are averted. Estimate based on GiveWell work here"
    B:C  =1/3   <- as written in B81  fmt 0.00
        values: B=0.3333333333, C=0.3333333333
[82] A="Units of values from costs averted" | D="Calculation"
    B:C  =B78*B80*B81   <- as written in B82  fmt #,##0
        values: B=18703.8294, C=18703.8294
[84] A="Initial results"
[85] A="Initial cost per life saved estimate" | D="Calculation"
    B:C  =B32/B60   <- as written in B85  fmt "$"#,##0
        values: B=2078.58758, C=1634.986592
[86] A="Total units of value generated" | D="Calculation"
    B:C  =B64+B73+B82   <- as written in B86  fmt #,##0
        values: B=248848.8679, C=229238.3708
[87] A="Units of value generated per dollar spent" | D="Calculation"
    B:C  =B86/B32   <- as written in B87  fmt #,##0.00
        values: B=0.05999517045, C=0.07697700606
[89] A="Initial cost-effectiveness estimate in multiples of cash transfers" | D="Calculation" [note]
    B:C  =B87/(335/100000)   <- as written in B89  fmt #,##0.0
        values: B=17.9090061, C=22.97821076
[91] A="Excluded effects"
[92] A="Total adjustment factor for excluded effects" | D="From "Adjustments for excluded effects" tab."
    B:C  =SUM('Adjustments for excluded effect'!$I:$I)   <- as written in B92  fmt 0.00%
        values: B=0.00472443837, C=0.00472443837
[94] A="Total units of value generated" | D="Calculation"
    B:C  =B86*(1+B92)   <- as written in B94  fmt #,##0
        values: B=250024.5391, C=230321.3933
[95] A="Units of value generated per dollar spent" | D="Calculation"
    B:C  =B94/B32   <- as written in B95  fmt #,##0.000
        values: B=0.06027861393, C=0.07734067918
[96] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments" | D="Calculation" [note]
    B:C  =B95/(335/100000)   <- as written in B96  fmt 0.0
        values: B=17.9936161, C=23.0867699
[98] A="Leverage/Funging adjustment" [note]
[99] A="Total expenditure attributable to different actors:"
[100] A="NGO"
    B:C  =B29   <- as written in B100  fmt "$"#,##0
        values: B=4147815, C=2978011
[101] A="Other philanthropic actors"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[102] A="Domestic government"
    B:C  =B31   <- as written in B102  fmt "$"#,##0
        values: B=0, C=0
[103] A="Total expenditure" | D="Calculation"
    B:C  =sum(B100:B102)   <- as written in B103  fmt "$"#,##0
        values: B=4147815, C=2978011
[105] A="Upstream / downstream expenditure"
[106] A="Expenditure causally upstream of our donation" [note] | D="Calculation"
    B:C  =sum(B100:B101)   <- as written in B106  fmt "$"#,##0
        values: B=4147815, C=2978011
[107] A="Expenditure causally downstream of our donation" [note]
    B:C  =sum(B102)   <- as written in B107  fmt "$"#,##0
        values: B=0, C=0
[109] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[110] A="Domestic government" [note]
    B:C  entered values: B=0.0056, C=0.0056  fmt #,##0.0000
[111] A="Other philanthropic actors" [note]
    B:C  entered values: B=0.0154, C=0.0154  fmt 0.0000
[113] A="Probability of scenarios in absence of philanthropic funding"
[114] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:C  entered values: B=0.05, C=0.05  fmt 0%
[115] A="Scenario 2: Other philanthropic actors would replace philanthropic costs" [note]
    B:C  entered values: B=0.05, C=0.05  fmt 0%
[116] A="Scenario 3: Program would go unfunded" [note]
    B:C  entered values: B=0.9, C=0.9  fmt 0%
[118] A="What fraction of the program would still happen?"
[119] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:C  entered values: B=0.8, C=0.8  fmt 0%
[120] A="Scenario 2: Other philanthropic actors would replace philanthropic costs" [note]
    B:C  entered values: B=1, C=1  fmt 0%
[121] A="Scenario 3: Program would go unfunded" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[123] A="Expected change in amount of funding spent on community health program by other actors in absence of philanthropic spending"
[124] A="Scenario 1: Government costs would replace philanthropic costs"
[125] A="Other philanthropic actors"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[126] A="Government financial costs" | D="Calculation"
    B:C  =-sum(B100)*B119   <- as written in B126  fmt "$"#,##0
        values: B=-3318252, C=-2382408.8
[127] A="Government in-kind costs"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[129] A="Scenario 2: Other philanthropic actors would replace philanthropic costs"
[130] A="Other philanthropic actors" | D="Calculation"
    B:C  =-sum(B100)*B120   <- as written in B130  fmt "$"#,##0
        values: B=-4147815, C=-2978011
[131] A="Government financial costs"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[132] A="Government in-kind costs"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[134] A="Scenario 3: Program would go unfunded"
[135] A="Other philanthropic actors"
    B:C  =B101   <- as written in B135  fmt "$"#,##0
        values: B=0, C=0
[136] A="Government financial costs"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[137] A="Government in-kind costs"
    B:C  =B102   <- as written in B137  fmt "$"#,##0
        values: B=0, C=0
[139] A="Expected $ crowded in (out)"
[140] A="Other philanthropic actors"
    B:C  =(B$114*B125)+(B$115*B130)+(B$116*B135)   <- as written in B140  fmt #,##0
        values: B=-207390.75, C=-148900.55
[141] A="Government financial costs" | D="Calculation"
    B:C  =(B$114*B126)+(B$115*B131)+(B$116*B136)   <- as written in B141  fmt #,##0
        values: B=-165912.6, C=-119120.44
[142] A="Government in-kind costs" | D="Calculation"
    B:C  =(B$114*B127)+(B$115*B132)+(B$116*B137)   <- as written in B142  fmt #,##0
        values: B=0, C=0
[143] A="Total" | D="Calculation"
    B:C  =sum(B140:B142)   <- as written in B143  fmt "$"#,##0
        values: B=-373303.35, C=-268020.99
[145] A="Counterfactual value of $ crowded in (out)"
[146] A="Other philanthropic actors"
    B:C  =B111   <- as written in B146  fmt 0.0000
        values: B=0.0154, C=0.0154
[147] A="Government financial costs"
    B:C  =B110   <- as written in B147  fmt #,##0.0000
        values: B=0.0056, C=0.0056
[148] A="Government in-kind costs"
    B:C  =B110   <- as written in B148  fmt #,##0.0000
        values: B=0.0056, C=0.0056
[150] A="Additional benefit (loss) from leverage/funging" | D="Calculation"
    B:C  =(PRODUCT(B143,B95)-(SUMPRODUCT(B146:B148,B140:B142)))   <- as written in B150  fmt #,##0
        values: B=-18379.2804, C=-17768.78247
[152] A="Total value of outcomes (after leverage/funging)" | D="Calculation"
    B:C  =(B94*(B29/B32))+B150   <- as written in B152  fmt #,##0.00
        values: B=231645.2586, C=212552.6109
[154] A="Results after leverage/funging"
[156] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging"
    B:C  =B152   <- as written in B156  fmt #,##0
        values: B=231645.2586, C=212552.6109
[157] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging" | D="Calculation"
    B:C  =B156/B29   <- as written in B157  fmt #,##0.000
        values: B=0.05584753868, C=0.07137401805
[158] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note] | D="Calculation"
    B:C  =B157/(335/100000)   <- as written in B158  fmt #,##0.0
        values: B=16.67090707, C=21.30567703
[159] A="% change in cost-effectiveness from leverage/funging" | D="Calculation"
    B:C  =B158/B96-1   <- as written in B159  fmt 0%
        values: B=-0.07350990617, C=-0.07714777255
[161] A="Share of benefits"
[162] A="Share of benefits coming from mortality averted"
    B:C  =B64/B$94   <- as written in B162  fmt 0.0%
        values: B=0.8991598351, C=0.8909355888
[163] A="Share of benefits coming from development effects"
    B:C  =B73/B$94   <- as written in B163  fmt 0.0%
        values: B=0.02132996711, C=0.02315466712
[164] A="Share of benefits coming from medical costs averted"
    B:C  =B82/B$94   <- as written in B164  fmt 0.0%
        values: B=0.07480797475, C=0.08120752108
[165] A="Share of benefits coming from excluded effects"
    B:C  =(B94-B86)/B$94   <- as written in B165  fmt 0.0%
        values: B=0.004702223008, C=0.004702223008
[167] A="Change in cost-effectiveness from adding downstream costs"
    B:C  =CEA!B158/B158   <- as written in B167  fmt #,##0.0
        values: B=1, C=1
```
