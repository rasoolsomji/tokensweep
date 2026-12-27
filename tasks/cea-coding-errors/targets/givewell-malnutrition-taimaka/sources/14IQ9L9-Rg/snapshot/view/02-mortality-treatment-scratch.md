# Mortality + Treatment (Scratch)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] O="Key"
[2] O="Came from GW CEA"
[3] A="Untreated mortality" | C="Gombe" | E="Used on other sheet?" | F="Notes" | G="All values from this sheet used in other sheets are copy/pasted, not linked. You will need to change the numbers manually!" | O="Came from Taimaka program data"
[4] A="Mortality rate in children 6-59 months with age structure of CMAM admissions" | O="Came from Taimaka research"
[5] A="U5 mortality rate (2019)" | F="This is the rate GW uses for Katsina. Checked 2018 DHS, Gombe 10 year U5 deaths per 1k live births is 1 death higher than Katsina (i.e. basically the same), so presumably this rate is very similar." | O="Calculation"
    C  entered values: C=0.0336  fmt 0.00%
    E  entered values: E=FALSE
[6] A="External validity adjustment for current food insecurity situation"
    C  =C130   <- as written in C6  fmt 0.00
        values: C=1.578947368
    E  entered values: E=FALSE
[7] A="Adjusted U5 mortality rate" | F="Calculation from GW"
    C  =C5*C6   <- as written in C7  fmt 0.00%
        values: C=0.05305263158
    E  entered values: E=FALSE
[8] A="Proportion of under-5 deaths that occur in children 6-59 months"
    C  entered values: C=0.63  fmt 0%
    E  entered values: E=FALSE
[9] A="Annualized mortality rate of children 6-59 months, 2019" | F="This is a calculation from GW that I don't fully understand - why is there a 60/54 adjustment? Used in ceiling analysis scratch."
    C  =(60/54)*C8*C7   <- as written in C9  fmt 0.00%
        values: C=0.03713684211
    E  entered values: E=TRUE
[11] A="Mortality age weighting factor for deaths occurring 6-11 months" | F="GW adjustment based on microdata from several different countries (including Nigeria) averaged together. Not entirely sure why not just using Nigeria data, but matching GW here for simplicity."
    C  entered values: C=1.744548287  fmt #,##0.00
    E  entered values: E=FALSE
[12] A="Mortality age weighting factor for deaths occurring 12-23 months"
    C  entered values: C=1.059190031  fmt #,##0.00
    E  entered values: E=FALSE
[13] A="Mortality age weighting factor for deaths occurring 24-35 months"
    C  entered values: C=1.043613707  fmt #,##0.00
    E  entered values: E=FALSE
[14] A="Mortality age weighting factor for deaths occurring 36-47 months"
    C  entered values: C=0.6230529595  fmt #,##0.00
    E  entered values: E=FALSE
[15] A="Mortality age weighting factor for deaths occurring 48-59 months"
    C  entered values: C=0.5295950156  fmt #,##0.00
    E  entered values: E=FALSE
[16] A="Estimated annual mortality rate for children 6-11 months" | F="Calculation from GW"
    C  =C$9*C11   <- as written in C16  fmt 0.00%
        values: C=0.06478701426
    E  entered values: E=FALSE
[17] A="Estimated annual mortality rate for children 12-23 months"
    C  =C$9*C12   <- as written in C17  fmt 0.00%
        values: C=0.03933497295
    E  entered values: E=FALSE
[18] A="Estimated annual mortality rate for children 24-35 months"
    C  =C$9*C13   <- as written in C18  fmt 0.00%
        values: C=0.03875651746
    E  entered values: E=FALSE
[19] A="Estimated annual mortality rate for children 36-47 months"
    C  =C$9*C14   <- as written in C19  fmt 0.00%
        values: C=0.02313821938
    E  entered values: E=FALSE
[20] A="Estimated annual mortality rate for children 48-59 months"
    C  =C$9*C15   <- as written in C20  fmt 0.00%
        values: C=0.01966748647
    E  entered values: E=FALSE
[21] A="Age breakdown at admission - 6-11 months" | F="From inputs, main sheet"
    C  =Main!B17   <- as written in C21  fmt 0.00%
        values: C=0.3649
    E  entered values: E=FALSE
[22] A="Age breakdown at admission - 12-23 months" | F="From inputs, main sheet"
    C  =Main!B18   <- as written in C22  fmt 0.00%
        values: C=0.4766
    E  entered values: E=FALSE
[23] A="Age breakdown at admission - 24-35 months" | F="From inputs, main sheet"
    C  =Main!B19   <- as written in C23  fmt 0.00%
        values: C=0.1283
    E  entered values: E=FALSE
[24] A="Age breakdown at admission - 36-47 months" | F="From inputs, main sheet"
    C  =Main!B20   <- as written in C24  fmt 0.00%
        values: C=0.0204
    E  entered values: E=FALSE
[25] A="Age breakdown at admission - 48-59 months" | F="From inputs, main sheet"
    C  =Main!B21   <- as written in C25  fmt 0.00%
        values: C=0.0098
    E  entered values: E=FALSE
[26] A="Avg. mortality rate in children 6-59 months w/ CMAM admissions age distribution" | F="Calculation from GW"
    C  =sumproduct(C16:C20,C21:C25)   <- as written in C26  fmt 0.00%
        values: C=0.04802505184
    E  entered values: E=FALSE
[28] A="Prevalence of MAM and SAM" | F="This calculation could be simplified b/c GW doesn't use the external validity adjustment they provision for in their sheet (and which we remove as a result here). Could skip complicated weighting on line 29 and just go straight to calculations on lines 31+32."
[29] A="Prevalence of untreated acute malnutrition (MAM and SAM) in children 6-59 months" | F="Calculation from GW, based on Taimaka program data - see below."
    C  =(C144+C145)*(1-(average.weighted(C161,C144,C162,C145)))   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  fmt 0.00%
        values: C=0.06052987676
    E  entered values: E=FALSE
[30] A="Prevalence of non-malnourished and treated malnourished children 6-59 months" | F="Calculation from GW"
    C  =1-C29   <- as written in C30  fmt 0.00%
        values: C=0.9394701232
    E  entered values: E=FALSE
[31] A="Prevalence of untreated SAM in children 6-59 months" | F="Calculation from GW. Used in ceiling analysis scratch."
    C  =C144*(1-C161)   <- as written in C31  fmt 0.00%
        values: C=0.01505045229
    E  entered values: E=TRUE
[32] A="Prevalence of untreated MAM in children 6-59 months" | F="Calculation from GW. Used in ceiling analysis scratch."
    C  =C29-C31   <- as written in C32  fmt 0.00%
        values: C=0.04547942447
    E  entered values: E=TRUE
[33]
    E  entered values: E=FALSE
[34] A="Mortality rate of untreated children by nutritional status"
    E  entered values: E=FALSE
[35] A="Mortality ratio for children 6-59 months with untreated SAM compared to non-malnourished and treated malnourished children"
    C  entered values: C=6.39  fmt 0.00
    E  entered values: E=FALSE
[36] A="Mortality ratio for children 6-59 months with untreated MAM compared to non-malnourished and treated malnourished children"
    C  entered values: C=2.44  fmt 0.00
    E  entered values: E=FALSE
[37] A="Mortality ratio for children 6-59 months with untreated acute malnutrition (MAM and SAM) compared to non-malnourished and treated malnourished children" | F="Calculation from GW. Higher overall mortality ratio than appears in original GW sheet because higher ratio of untreated SAM:MAM in our prevalence/coverage data."
    C  =average.weighted(C35:C36,C31:C32)   <- Google-only formula recovered from the export wrapper, as in C37; the stored result is all the export keeps  fmt 0.00
        values: C=3.42214782
    E  entered values: E=FALSE
[38] A="Annual all-cause mortality rate of non-malnourished and treated malnourished children 6-59 months" | F="Calculation from GW."
    C  =C26/(C29*C37+C30)   <- as written in C38  fmt 0.00%
        values: C=0.04188429818
    E  entered values: E=FALSE
[39] A="Annual all-cause mortality rate of children 6-59 months with untreated SAM" | F="Calculation from GW. Higher than rate in GW CEA, but not crazily so. Is higher b/c baseline mortality rate for non-malnourished is higher, b/c mortality rate is same but prevalence is lower (again, not all that confident in our prevalence data). Used on main sheet and in ceiling analysis scratch."
    C  =C38*C35   <- as written in C39  fmt 0.00%
        values: C=0.2676406653
    E  entered values: E=TRUE
[40] A="Annual all-cause mortality rate of children 6-59 months with untreated MAM" | F="Calculation from GW. Higher than rate in GW CEA, but not crazily so. Is higher b/c baseline mortality rate for non-malnourished is higher, b/c mortality rate is same but prevalence is lower (again, not all that confident in our prevalence data). Used on main sheet and in ceiling analysis scratch."
    C  =C38*C36   <- as written in C40  fmt 0.00%
        values: C=0.1021976875
    E  entered values: E=TRUE
[42] A="Percent of total mortality occurring in non-malnourished children 6-59 months" [note] | F="Calculation from GW. End up seeing a lot higher % of mortality coming from non-malnourished kids, I think b/c our prevalence is way lower."
    C  =(C38*C30)/((C38*C30)+(C40*C32)+(C39*C31))   <- as written in C42  fmt 0.00%
        values: C=0.819344181
    E  entered values: E=FALSE
[43] A="Percent of total mortality occurring in SAM children 6-59 months" [note] | F="Calculation from GW"
    C  =(C39*C31)/((C38*C30)+(C40*C32)+(C39*C31))   <- as written in C43  fmt 0.00%
        values: C=0.08387524654
    E  entered values: E=FALSE
[44] A="Percent of total mortality occurring in MAM children 6-59 months" [note] | F="Calculation from GW"
    C  =(C40*C32)/((C38*C30)+(C40*C32)+(C39*C31))   <- as written in C44  fmt 0.00%
        values: C=0.09678057251
    E  entered values: E=FALSE
[48] A="Treatment Effect" | F="GW gets treatment effect estimates from Table 10 of Roodman's paper. Unfortunately, these estimates are way too small of a change in WHZ relative to our program to be realistic estimates of risk ratios. We want to estimate much larger changes, so we need to try a difference approach."
[49] F="The problem is that Roodman's underlying statistical processes aren't things we can recreate, so we have to very roughly try to proxy treatment effect using the data he does make available. We attempt to do this using risk ratios from Table 9, was the 'wfh low' and 'wfh high' values are roughly analogous to our program changes (more so for SAM than MAM admittedly). We make crude adjustments from h…"
[50] F="Notably this also assumes that the numbers from table 9 and table 10 are otherwise interchangeable (in terms of statistical processes by which they are generated) - this appears to be true, but not something I am sure of."
[51] A="Average SAM WHZ on admission, all non-excluded patients" | F="As of 3/22/24. Includes defaulters, deaths, etc."
    C,E  entered values: C=-3.527, E=FALSE
[52] A="Average SAM WHZ on exit, all non-excluded patients" | F="As of 3/22/24. Includes defaulters, deaths, etc."
    C,E  entered values: C=-0.325, E=FALSE
[53] A="Average gain"
    C  =abs(C51-C52)   <- as written in C53
        values: C=3.202
    E  entered values: E=FALSE
[54] A="Roodman, Table 9 estimated risk ratio, SAM"
    C,E  entered values: C=6.39, E=FALSE
[55] A="Roodman, WHZ-low, Table 9, SAM"
    C,E  entered values: C=-3.57, E=FALSE
[56] A="Roodman, WHZ-high, Table 9, SAM"
    C,E  entered values: C=-0.16, E=FALSE
[57] A="Average gain"
    C  =abs(C55-C56)   <- as written in C57
        values: C=3.41
    E  entered values: E=FALSE
[58] A="Adjusted estimated risk ratio, SAM" | F="Adjusted based on ratio between our observed average gain and Roodman's average gain. Used in main sheet."
    C  =C54*C53/C57   <- as written in C58  fmt 0.00
        values: C=6.000228739
    E  entered values: E=TRUE
[60] A="Average MAM WHZ on admission, all non-excluded patients" | F="As of 3/22/24. Includes defaulters, deaths, etc."
    C,E  entered values: C=-2.129, E=FALSE
[61] A="Average MAM WHZ on exit, all non-excluded patients" | F="As of 3/22/24. Includes defaulters, deaths, etc."
    C,E  entered values: C=-0.617, E=FALSE
[62] A="Average gain"
    C  =abs(C60-C61)   <- as written in C62
        values: C=1.512
    E  entered values: E=FALSE
[63] A="Roodman, Table 9 estimated risk ratio, MAM"
    C,E  entered values: C=2.44, E=FALSE
[64] A="Roodman, WHZ-low, Table 9, MAM"
    C,E  entered values: C=-2.39, E=FALSE
[65] A="Roodman, WHZ-high, Table 9, MAM"
    C,E  entered values: C=-0.16, E=FALSE
[66] A="Average gain"
    C  =abs(C64-C65)   <- as written in C66
        values: C=2.23
    E  entered values: E=FALSE
[67] A="Adjusted estimated risk ratio, MAM" | F="Used in main sheet. Notably, this is actually slightly less than the benefit estimated in Table 10 for Roodman for normal MAM treatment (going from -2.39 -> -1.61, a much smaller change), which to me implies that this esimation method is probably overly downward adjusting the risk ratios"
    C  =C63*C62/C66   <- as written in C67  fmt 0.00
        values: C=1.65438565
    E  entered values: E=TRUE
[69] A="Caseload/Treatment Change"
[70] A="Projected number of cases treated by Taimaka" | B="Average"
    C:E  entered values: C=2025, D=2026, E=2027
[71] A="Total caseload per year"
    B  =AVERAGE(C71:E71)   <- as written in B71  fmt 0
        values: B=25000
    C:E  entered values: C=15000, D=25000, E=35000
[72] A="Number of MAM cases treated, avg. 2023-2025"
    B:E  entered values: B=0, C=0, D=0, E=0
[73] A="Number of SAM cases treated, avg. 2023-2025"
    B  =average(C73:E73)   <- as written in B73  (pattern 1 of 2 in this row)
        values: B=25000
    C:E  =C71   <- as written in C73  (pattern 2 of 2 in this row)
        values: C=15000, D=25000, E=35000
[75] A="Estimated counterfactual number treated by government in absence of Taimaka" | B="Average" | F="These are really guesstimates based on observations of government programming, not much else. Came up with a # of kids I thought would be realistic for gov to treat, held that steady and divided by our caseload to come up with %."
    C:E  entered values: C=2023, D=2024, E=2025
[76] A="Percentage of cases that Taimaka treats that would be treated without Taimaka (MAM)"
[77] A="Percentage of cases that Taimaka treats that would be treated without Taimaka (SAM)"
    B  =average(C77:E77)   <- as written in B77  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.02253968254
    C:E  =500/C73   <- as written in C77  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.03333333333, D=0.02, E=0.01428571429
[79] A="Cases treated w/ Taimaka" | F="This matches GW's methodology, just simplifies the steps in the calculation. (see 'Treatment Change' sheet in their main model)"
[80] A="MAM cases who would have received no treatment" | F="Used in main model."
    B  =B72*(1-B76)   <- as written in B80  fmt 0
        values: B=0
    E  entered values: E=TRUE
[81] A="SAM cases who would have received no treatment" | F="Used in main model."
    B  =B73*(1-B77)   <- as written in B81  fmt 0
        values: B=24436.50794
    E  entered values: E=TRUE
[82] A="MAM cases who would have received gov treatment" | F="Used in main model."
    B  =B72*B76   <- as written in B82  fmt 0
        values: B=0
    E  entered values: E=TRUE
[83] A="SAM cases who would have received gov treatment" | F="Used in main model."
    B  =B73*B77   <- as written in B83  fmt 0
        values: B=563.4920635
    E  entered values: E=TRUE
[85] A="Children treated w/ Taimaka"
[86] A="Ratio of children treated to total cases treated" | F="i.e., 95% of cases treated are unique children, not repeat cases, in a given year. This is what GiveWell uses for Nigeria - strikes me as very optimistic."
    B  entered values: B=0.95  fmt 0%
    E  entered values: E=FALSE
[87] A="MAM children who would have received no treatment" | F="Used in main model."
    B  =B$86*B80   <- as written in B87  fmt 0
        values: B=0
    E  entered values: E=TRUE
[88] A="SAM children who would have received no treatment" | F="Used in main model."
    B  =B$86*B81   <- as written in B88  fmt 0
        values: B=23214.68254
    E  entered values: E=TRUE
[89] A="MAM children who would have received gov treatment" | F="Used in main model."
    B  =B$86*B82   <- as written in B89  fmt 0
        values: B=0
    E  entered values: E=TRUE
[90] A="SAM children who would have received gov treatment" | F="Used in main model."
    B  =B$86*B83   <- as written in B90  fmt 0
        values: B=535.3174603
    E  entered values: E=TRUE
[97] A="Supplementary Calculations"
[98] A="Food Insecurity Adjustment" | C="Gombe IPC Classification" | F="From FEWS net data for Nigeria. Mirrors research + calculation GW did."
[99]
    A  entered values: A=42005  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[100]
    A  entered values: A=42095  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[101]
    A  entered values: A=42186  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[102]
    A  entered values: A=42278  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[103]
    A  entered values: A=42401  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[104]
    A  entered values: A=42522  fmt mmmm yyyy
    C,E  entered values: C=1, E=FALSE
[105]
    A  entered values: A=42644  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[106]
    A  entered values: A=42767  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[107]
    A  entered values: A=42887  fmt mmm yyyy
    C,E  entered values: C=2, E=FALSE
[108]
    A  entered values: A=43009  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[109]
    A  entered values: A=43132  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[110]
    A  entered values: A=43252  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[111]
    A  entered values: A=43617  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[112]
    A  entered values: A=43862  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[113]
    A  entered values: A=44105  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[114]
    A  entered values: A=44228  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[115] F="In some of these, only part of the state was coded as 'stressed' - I chose the score based on the score of the LGAs we are implementing in"
    A  entered values: A=44348  fmt mmm yyyy
    C,E  entered values: C=2, E=FALSE
[116]
    A  entered values: A=44470  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[117]
    A  entered values: A=44593  fmt mmm yyyy
    C,E  entered values: C=2, E=FALSE
[118]
    A  entered values: A=44713  fmt mmm yyyy
    C,E  entered values: C=2, E=FALSE
[119]
    A  entered values: A=44835  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[121] A="Annual averages"
[122]
    A,E  entered values: A=2015, E=FALSE
    C  =AVERAGE(C99:C102)   <- as written in C122
        values: C=1
[123]
    A,E  entered values: A=2016, E=FALSE
    C  =average(C103:C105)   <- as written in C123
        values: C=1
[124]
    A,E  entered values: A=2017, E=FALSE
    C  =average(C106:C108)   <- as written in C124  fmt 0.0
        values: C=1.333333333
[125]
    A,E  entered values: A=2018, E=FALSE
    C  =average(C109:C110)   <- as written in C125
        values: C=1
[126]
    A,E  entered values: A=2019, E=FALSE
    C  =C111   <- as written in C126
        values: C=1
[127]
    A,E  entered values: A=2020, E=FALSE
    C  =average(C112:C113)   <- as written in C127
        values: C=1
[128] A="2015-2020"
    C  =average(C122:C127)   <- as written in C128  fmt 0.00
        values: C=1.055555556
    E  entered values: E=FALSE
[129]
    A,E  entered values: A=2022, E=FALSE
    C  =average(C117:C119)   <- as written in C129  fmt 0.00
        values: C=1.666666667
[130] A="Ratio of 2022 to 2015-2020 average"
    C  =C129/C128   <- as written in C130  fmt 0.00
        values: C=1.578947368
    E  entered values: E=FALSE
[132] A="GAM Prevalence" | F="From our mass MUAC screenings. Undercounts prevalence in terms of how we admit cases, b/c we also use WFH."
[133] A="SAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=208, E=FALSE
[134] A="MAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=698, E=FALSE
[135] A="Healthy children 6-59 months, MUAC, February screening"
    C,E  entered values: C=9039, E=FALSE
[136] A="Proxy SAM prevalence - February 2024"
    C  =C133/sum(C133:C135)   <- as written in C136  fmt 0.00%
        values: C=0.02091503268
    E  entered values: E=FALSE
[137] A="Proxy MAM prevalence - February 2024"
    C  =C134/sum(C133:C135)   <- as written in C137  fmt 0.00%
        values: C=0.07018602313
    E  entered values: E=FALSE
[138] A="SAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=825, E=FALSE
[139] A="MAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=1891, E=FALSE
[140] A="Healthy children 6-59 months, MUAC, October screening"
    C,E  entered values: C=17406, E=FALSE
[141] A="Proxy SAM prevalence - October 2023"
    C  =C138/sum(C138:C140)   <- as written in C141  fmt 0.00%
        values: C=0.04099990061
    E  entered values: E=FALSE
[142] A="Proxy MAM prevalence - October 2023"
    C  =C139/sum(C138:C140)   <- as written in C142  fmt 0.00%
        values: C=0.09397674187
    E  entered values: E=FALSE
[144] A="Best SAM prevalence estimate"
    C  =AVERAGE(C136,C141)   <- as written in C144  fmt 0.00%
        values: C=0.03095746664
    E  entered values: E=FALSE
[145] A="Best MAM prevalence estimate"
    C  =average(C137,C142)   <- as written in C145  fmt 0.00%
        values: C=0.0820813825
    E  entered values: E=FALSE
[147] A="Coverage" | F="Generally skeptical of this way of calculating coverage. Point in time nature feels off."
[148] A="Ever-enrolled SAM children 6-59 months, MUAC, February screening" | F="From our mass MUAC screenings. No WFH included, which probably skews this coverage estimate higher than reality, as my guess is we have better coverage for MUAC cases than WFH cases b/c that is what CMs screen for. Also probably not enough data points over the course of a full year for an accurate estimate (e.g., I expect coverage to be lower in like August but we don't have data for that). Feb is…"
    C,E  entered values: C=124, E=FALSE
[149] A="Never-enrolled SAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=84, E=FALSE
[150] A="Ever-enrolled MAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=325, E=FALSE
[151] A="Never-enrolled MAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=373, E=FALSE
[152] A="Proxy SAM coverage - February 2024"
    C  =C148/(C148+C149)   <- as written in C152  fmt 0.00%
        values: C=0.5961538462
    E  entered values: E=FALSE
[153] A="Proxy MAM coverage - February 2024"
    C  =C150/(C150+C151)   <- as written in C153  fmt 0.00%
        values: C=0.4656160458
    E  entered values: E=FALSE
[154] A="Ever-enrolled SAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=356, E=FALSE
[155] A="Never-enrolled SAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=469, E=FALSE
[156] A="Ever-enrolled MAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=806, E=FALSE
[157] A="Never-enrolled MAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=1085, E=FALSE
[158] A="Proxy SAM coverage - October 2023"
    C  =C154/(C154+C155)   <- as written in C158  fmt 0.00%
        values: C=0.4315151515
    E  entered values: E=FALSE
[159] A="Proxy MAM coverage - October 2023"
    C  =C156/(C156+C157)   <- as written in C159  fmt 0.00%
        values: C=0.4262295082
    E  entered values: E=FALSE
[161] A="Best SAM coverage estimate" | F="Used in mortality ceiling analysis scratch."
    C  =average(C152,C158)   <- as written in C161  fmt 0.00%
        values: C=0.5138344988
    E  entered values: E=TRUE
[162] A="Best MAM coverage estimate" | F="Used in mortality ceiling analysis scratch."
    C  =average(C153,C159)   <- as written in C162  fmt 0.00%
        values: C=0.445922777
    E  entered values: E=TRUE
```
