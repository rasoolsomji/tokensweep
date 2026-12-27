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
    C  =C128   <- as written in C6  fmt 0.00
        values: C=1.578947368
    E  entered values: E=FALSE
[7] A="Adjusted U5 mortality rate" | F="Calculation from GW"
    C  =C5*C6   <- as written in C7  fmt 0.00%
        values: C=0.05305263158
    E  entered values: E=FALSE
[8] A="Proportion of under-5 deaths that occur in children 6-59 months"
    C  entered values: C=0.63  fmt 0%
    E  entered values: E=FALSE
[9] A="Annualized mortality rate of children 6-59 months, 2019" | F="This is a calculation from GW that I don't fully understand - why the 60/54 adjustment? Used in ceiling analysis scratch."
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
    C  =Main!B15   <- as written in C21  fmt 0.00%
        values: C=0.3649
    E  entered values: E=FALSE
[22] A="Age breakdown at admission - 12-23 months" | F="From inputs, main sheet"
    C  =Main!B16   <- as written in C22  fmt 0.00%
        values: C=0.4766
    E  entered values: E=FALSE
[23] A="Age breakdown at admission - 24-35 months" | F="From inputs, main sheet"
    C  =Main!B17   <- as written in C23  fmt 0.00%
        values: C=0.1283
    E  entered values: E=FALSE
[24] A="Age breakdown at admission - 36-47 months" | F="From inputs, main sheet"
    C  =Main!B18   <- as written in C24  fmt 0.00%
        values: C=0.0204
    E  entered values: E=FALSE
[25] A="Age breakdown at admission - 48-59 months" | F="From inputs, main sheet"
    C  =Main!B19   <- as written in C25  fmt 0.00%
        values: C=0.0098
    E  entered values: E=FALSE
[26] A="Avg. mortality rate in children 6-59 months w/ CMAM admissions age distribution" | F="Calculation from GW"
    C  =sumproduct(C16:C20,C21:C25)   <- as written in C26  fmt 0.00%
        values: C=0.04802505184
    E  entered values: E=FALSE
[28] A="Prevalence of MAM and SAM" | F="This calculation could be simplified b/c GW doesn't use the external validity adjustment they provision for in their sheet (and which we remove as a result here). Could skip complicated weighting on line 29 and just go straight to calculations on lines 31+32."
[29] A="Prevalence of untreated acute malnutrition (MAM and SAM) in children 6-59 months" | F="Calculation from GW, based on Taimaka program data - see below."
    C  =(C142+C143)*(1-(average.weighted(C159,C142,C160,C143)))   <- Google-only formula recovered from the export wrapper, as in C29; the stored result is all the export keeps  fmt 0.00%
        values: C=0.06052987676
    E  entered values: E=FALSE
[30] A="Prevalence of non-malnourished and treated malnourished children 6-59 months" | F="Calculation from GW"
    C  =1-C29   <- as written in C30  fmt 0.00%
        values: C=0.9394701232
    E  entered values: E=FALSE
[31] A="Prevalence of untreated SAM in children 6-59 months" | F="Calculation from GW. Used in ceiling analysis scratch."
    C  =C142*(1-C159)   <- as written in C31  fmt 0.00%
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
[46] A="Treatment Effect" | F="GW gets treatment effect estimates from Table 10 of Roodman's paper. Unfortunately, these estimates are way too small of a change in WHZ relative to our program to be realistic estimates of risk ratios. We want to estimate much larger changes, so we need to try a difference approach."
[47] F="The problem is that Roodman's underlying statistical processes aren't things we can recreate, so we have to very roughly try to proxy treatment effect using the data he does make available. We attempt to do this using risk ratios from Table 9, was the 'wfh low' and 'wfh high' values are roughly analogous to our program changes (more so for SAM than MAM admittedly). We make crude adjustments from h…"
[48] F="Notably this also assumes that the numbers from table 9 and table 10 are otherwise interchangeable (in terms of statistical processes by which they are generated) - this appears to be true, but not something I am sure of."
[49] A="Average SAM WHZ on admission, all non-excluded patients" | F="As of 3/22/24. Includes defaulters, deaths, etc."
    C,E  entered values: C=-3.527, E=FALSE
[50] A="Average SAM WHZ on exit, all non-excluded patients" | F="As of 3/22/24. Includes defaulters, deaths, etc."
    C,E  entered values: C=-0.325, E=FALSE
[51] A="Average gain"
    C  =abs(C49-C50)   <- as written in C51
        values: C=3.202
    E  entered values: E=FALSE
[52] A="Roodman, Table 9 estimated risk ratio, SAM"
    C,E  entered values: C=6.39, E=FALSE
[53] A="Roodman, WHZ-low, Table 9, SAM"
    C,E  entered values: C=-3.57, E=FALSE
[54] A="Roodman, WHZ-high, Table 9, SAM"
    C,E  entered values: C=-0.16, E=FALSE
[55] A="Average gain"
    C  =abs(C53-C54)   <- as written in C55
        values: C=3.41
    E  entered values: E=FALSE
[56] A="Adjusted estimated risk ratio, SAM" | F="Adjusted based on ratio between our observed average gain and Roodman's average gain. Used in main sheet."
    C  =C52*C51/C55   <- as written in C56  fmt 0.00
        values: C=6.000228739
    E  entered values: E=TRUE
[58] A="Average MAM WHZ on admission, all non-excluded patients" | F="As of 3/22/24. Includes defaulters, deaths, etc."
    C,E  entered values: C=-2.129, E=FALSE
[59] A="Average MAM WHZ on exit, all non-excluded patients" | F="As of 3/22/24. Includes defaulters, deaths, etc."
    C,E  entered values: C=-0.617, E=FALSE
[60] A="Average gain"
    C  =abs(C58-C59)   <- as written in C60
        values: C=1.512
    E  entered values: E=FALSE
[61] A="Roodman, Table 9 estimated risk ratio, MAM"
    C,E  entered values: C=2.44, E=FALSE
[62] A="Roodman, WHZ-low, Table 9, MAM"
    C,E  entered values: C=-2.39, E=FALSE
[63] A="Roodman, WHZ-high, Table 9, MAM"
    C,E  entered values: C=-0.16, E=FALSE
[64] A="Average gain"
    C  =abs(C62-C63)   <- as written in C64
        values: C=2.23
    E  entered values: E=FALSE
[65] A="Adjusted estimated risk ratio, MAM" | F="Used in main sheet. Notably, this is actually slightly less than the benefit estimated in Table 10 for Roodman for normal MAM treatment (going from -2.39 -> -1.61, a much smaller change), which to me implies that this esimation method is probably overly downward adjusting the risk ratios"
    C  =C61*C60/C64   <- as written in C65  fmt 0.00
        values: C=1.65438565
    E  entered values: E=TRUE
[67] A="Caseload/Treatment Change"
[68] A="Projected number of cases treated by Taimaka" | B="Average"
    C:E  entered values: C=2023, D=2024, E=2025
[69] A="Total caseload per year"
    B  =AVERAGE(C69:E69)   <- as written in B69  fmt 0
        values: B=9000
    C:E  entered values: C=4500, D=9000, E=13500
[70] A="Number of MAM cases treated, avg. 2023-2025"
    B  =average(C70:E70)   <- as written in B70  (pattern 1 of 2 in this row)
        values: B=2700
    C:E  =0.3*C69   <- as written in C70  (pattern 2 of 2 in this row)
        values: C=1350, D=2700, E=4050
[71] A="Number of SAM cases treated, avg. 2023-2025"
    B  =average(C71:E71)   <- as written in B71  (pattern 1 of 2 in this row)
        values: B=6300
    C:E  =0.7*C69   <- as written in C71  (pattern 2 of 2 in this row)
        values: C=3150, D=6300, E=9450
[73] A="Estimated counterfactual number treated by government in absence of Taimaka" | B="Average" | F="These are really guestimates based on observations of government programming, not much else. Came up with a # of kids I thought would be realistic for gov to treat, held that steady and divided by our caseload to come up with %."
    C:E  entered values: C=2023, D=2024, E=2025
[74] A="Percentage of cases that Taimaka treats that would be treated without Taimaka (MAM)"
    B  =average(C74:E74)   <- as written in B74  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.04526748971
    C:E  =100/C70   <- as written in C74  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.07407407407, D=0.03703703704, E=0.02469135802
[75] A="Percentage of cases that Taimaka treats that would be treated without Taimaka (SAM)"
    B  =average(C75:E75)   <- as written in B75  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.09700176367
    C:E  =500/C71   <- as written in C75  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1587301587, D=0.07936507937, E=0.05291005291
[77] A="Cases treated w/ Taimaka" | F="This matches GW's methodology, just simplifies the steps in the calculation. (see 'Treatment Change' sheet in their main model)"
[78] A="MAM cases who would have received no treatment" | F="Used in main model."
    B  =B70*(1-B74)   <- as written in B78  fmt 0
        values: B=2577.777778
    E  entered values: E=TRUE
[79] A="SAM cases who would have received no treatment" | F="Used in main model."
    B  =B71*(1-B75)   <- as written in B79  fmt 0
        values: B=5688.888889
    E  entered values: E=TRUE
[80] A="MAM cases who would have received gov treatment" | F="Used in main model."
    B  =B70*B74   <- as written in B80  fmt 0
        values: B=122.2222222
    E  entered values: E=TRUE
[81] A="SAM cases who would have received gov treatment" | F="Used in main model."
    B  =B71*B75   <- as written in B81  fmt 0
        values: B=611.1111111
    E  entered values: E=TRUE
[83] A="Children treated w/ Taimaka"
[84] A="Ratio of children treated to total cases treated" | F="i.e., 95% of cases treated are unique children, not repeat cases, in a given year. This is what GiveWell uses for Nigeria - strikes me as very optimistic."
    B  entered values: B=0.95  fmt 0%
    E  entered values: E=FALSE
[85] A="MAM children who would have received no treatment" | F="Used in main model."
    B  =B$84*B78   <- as written in B85  fmt 0
        values: B=2448.888889
    E  entered values: E=TRUE
[86] A="SAM children who would have received no treatment" | F="Used in main model."
    B  =B$84*B79   <- as written in B86  fmt 0
        values: B=5404.444444
    E  entered values: E=TRUE
[87] A="MAM children who would have received gov treatment" | F="Used in main model."
    B  =B$84*B80   <- as written in B87  fmt 0
        values: B=116.1111111
    E  entered values: E=TRUE
[88] A="SAM children who would have received gov treatment" | F="Used in main model."
    B  =B$84*B81   <- as written in B88  fmt 0
        values: B=580.5555556
    E  entered values: E=TRUE
[95] A="Supplementary Calculations"
[96] A="Food Insecurity Adjustment" | C="Gombe IPC Classification" | F="From FEWS net data for Nigeria. Mirrors research + calculation GW did."
[97]
    A  entered values: A=42005  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[98]
    A  entered values: A=42095  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[99]
    A  entered values: A=42186  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[100]
    A  entered values: A=42278  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[101]
    A  entered values: A=42401  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[102]
    A  entered values: A=42522  fmt mmmm yyyy
    C,E  entered values: C=1, E=FALSE
[103]
    A  entered values: A=42644  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[104]
    A  entered values: A=42767  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[105]
    A  entered values: A=42887  fmt mmm yyyy
    C,E  entered values: C=2, E=FALSE
[106]
    A  entered values: A=43009  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[107]
    A  entered values: A=43132  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[108]
    A  entered values: A=43252  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[109]
    A  entered values: A=43617  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[110]
    A  entered values: A=43862  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[111]
    A  entered values: A=44105  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[112]
    A  entered values: A=44228  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[113] F="In some of these, only part of the state was coded as 'stressed' - I chose the score based on the score of the LGAs we are implementing in"
    A  entered values: A=44348  fmt mmm yyyy
    C,E  entered values: C=2, E=FALSE
[114]
    A  entered values: A=44470  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[115]
    A  entered values: A=44593  fmt mmm yyyy
    C,E  entered values: C=2, E=FALSE
[116]
    A  entered values: A=44713  fmt mmm yyyy
    C,E  entered values: C=2, E=FALSE
[117]
    A  entered values: A=44835  fmt mmm yyyy
    C,E  entered values: C=1, E=FALSE
[119] A="Annual averages"
[120]
    A,E  entered values: A=2015, E=FALSE
    C  =AVERAGE(C97:C100)   <- as written in C120
        values: C=1
[121]
    A,E  entered values: A=2016, E=FALSE
    C  =average(C101:C103)   <- as written in C121
        values: C=1
[122]
    A,E  entered values: A=2017, E=FALSE
    C  =average(C104:C106)   <- as written in C122  fmt 0.0
        values: C=1.333333333
[123]
    A,E  entered values: A=2018, E=FALSE
    C  =average(C107:C108)   <- as written in C123
        values: C=1
[124]
    A,E  entered values: A=2019, E=FALSE
    C  =C109   <- as written in C124
        values: C=1
[125]
    A,E  entered values: A=2020, E=FALSE
    C  =average(C110:C111)   <- as written in C125
        values: C=1
[126] A="2015-2020"
    C  =average(C120:C125)   <- as written in C126  fmt 0.00
        values: C=1.055555556
    E  entered values: E=FALSE
[127]
    A,E  entered values: A=2022, E=FALSE
    C  =average(C115:C117)   <- as written in C127  fmt 0.00
        values: C=1.666666667
[128] A="Ratio of 2022 to 2015-2020 average"
    C  =C127/C126   <- as written in C128  fmt 0.00
        values: C=1.578947368
    E  entered values: E=FALSE
[130] A="GAM Prevalence" | F="From our mass MUAC screenings. Undercounts prevalence in terms of how we admit cases, b/c we also use WFH."
[131] A="SAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=208, E=FALSE
[132] A="MAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=698, E=FALSE
[133] A="Healthy children 6-59 months, MUAC, February screening"
    C,E  entered values: C=9039, E=FALSE
[134] A="Proxy SAM prevalence - February 2024"
    C  =C131/sum(C131:C133)   <- as written in C134  fmt 0.00%
        values: C=0.02091503268
    E  entered values: E=FALSE
[135] A="Proxy MAM prevalence - February 2024"
    C  =C132/sum(C131:C133)   <- as written in C135  fmt 0.00%
        values: C=0.07018602313
    E  entered values: E=FALSE
[136] A="SAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=825, E=FALSE
[137] A="MAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=1891, E=FALSE
[138] A="Healthy children 6-59 months, MUAC, October screening"
    C,E  entered values: C=17406, E=FALSE
[139] A="Proxy SAM prevalence - October 2023"
    C  =C136/sum(C136:C138)   <- as written in C139  fmt 0.00%
        values: C=0.04099990061
    E  entered values: E=FALSE
[140] A="Proxy MAM prevalence - October 2023"
    C  =C137/sum(C136:C138)   <- as written in C140  fmt 0.00%
        values: C=0.09397674187
    E  entered values: E=FALSE
[142] A="Best SAM prevalence estimate"
    C  =AVERAGE(C134,C139)   <- as written in C142  fmt 0.00%
        values: C=0.03095746664
    E  entered values: E=FALSE
[143] A="Best MAM prevalence estimate"
    C  =average(C135,C140)   <- as written in C143  fmt 0.00%
        values: C=0.0820813825
    E  entered values: E=FALSE
[145] A="Coverage" | F="Generally kinda skeptical of this way of calculating coverage. Point in time nature feels off."
[146] A="Ever-enrolled SAM children 6-59 months, MUAC, February screening" | F="From our mass MUAC screenings. No WFH included, which probably skews this coverage estimate higher than reality, as my guess is we have better coverage for MUAC cases than WFH cases b/c that is what CMs screen for. Also probably not enough data points over the course of a full year for an accurate estimate (e.g., I expect coverage to be lower in like August but we don't have data for that). Feb is…"
    C,E  entered values: C=124, E=FALSE
[147] A="Never-enrolled SAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=84, E=FALSE
[148] A="Ever-enrolled MAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=325, E=FALSE
[149] A="Never-enrolled MAM children 6-59 months, MUAC, February screening"
    C,E  entered values: C=373, E=FALSE
[150] A="Proxy SAM coverage - February 2024"
    C  =C146/(C146+C147)   <- as written in C150  fmt 0.00%
        values: C=0.5961538462
    E  entered values: E=FALSE
[151] A="Proxy MAM coverage - February 2024"
    C  =C148/(C148+C149)   <- as written in C151  fmt 0.00%
        values: C=0.4656160458
    E  entered values: E=FALSE
[152] A="Ever-enrolled SAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=356, E=FALSE
[153] A="Never-enrolled SAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=469, E=FALSE
[154] A="Ever-enrolled MAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=806, E=FALSE
[155] A="Never-enrolled MAM children 6-59 months, MUAC, October screening"
    C,E  entered values: C=1085, E=FALSE
[156] A="Proxy SAM coverage - October 2023"
    C  =C152/(C152+C153)   <- as written in C156  fmt 0.00%
        values: C=0.4315151515
    E  entered values: E=FALSE
[157] A="Proxy MAM coverage - October 2023"
    C  =C154/(C154+C155)   <- as written in C157  fmt 0.00%
        values: C=0.4262295082
    E  entered values: E=FALSE
[159] A="Best SAM coverage estimate" | F="Used in mortality ceiling analysis scratch."
    C  =average(C150,C156)   <- as written in C159  fmt 0.00%
        values: C=0.5138344988
    E  entered values: E=TRUE
[160] A="Best MAM coverage estimate" | F="Used in mortality ceiling analysis scratch."
    C  =average(C151,C157)   <- as written in C160  fmt 0.00%
        values: C=0.445922777
    E  entered values: E=TRUE
```
