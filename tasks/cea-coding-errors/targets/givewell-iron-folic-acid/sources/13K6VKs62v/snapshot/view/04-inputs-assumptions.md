# Inputs & Assumptions

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Assumptions" | C="Rajasthan" | D="MP" | E="Jharkhand" | F="Haryana" | G="Uttarakhand" | H="Explanation" | I="Source"
[2] A="Technical Assistance Program Coverage Inputs"
[3] B="Coverage Increase Year 1" | H="These are percentage point increases determined by an internal analysis using DtW coverage data over time"
    C:G  entered values: C=0.07, D=0.07, E=0.07, F=0.07, G=0.07  fmt 0%
[4] B="Coverage Increase Year 2 relative to baseline"
    C:F  =C3+7%   <- as written in C4  fmt 0%
        values: C=0.14, D=0.14, E=0.14, F=0.14
    G  entered values: G=0.14  fmt 0%
[5] B="Coverage Increase Year 3 relative to baseline"
    C:F  =C4+7%   <- as written in C5  fmt 0%
        values: C=0.21, D=0.21, E=0.21, F=0.21
    G  entered values: G=0.21  fmt 0%
[6] A="Government Program Coverage Inputs (Counterfactual)"
[7] B="Coverage Increase Year 1" | H="These counterfactual estimates are based on in-country knowledge and the current partner landscape, though we have high uncertainty around these inputs. We plan to update these inputs using data collected from non-TA states to use non-TA state progress as a proxy for how these 4 states may have performed without TA."
    C:G  entered values: C=0, D=0, E=0, F=0, G=0  fmt 0%
[8] B="Coverage Increase Year 2 relative to baseline"
    C:G  entered values: C=0.02, D=0.02, E=0.02, F=0.02, G=0.02  fmt 0%
[9] B="Coverage Increase Year 3 relative to baseline"
    C:G  entered values: C=0.04, D=0.04, E=0.04, F=0.04, G=0.04  fmt 0%
[10] A="Target Populations: Public School & Out-of-school"
[11] B="0-5 year olds" | H="These are the government targets proposed for 2020-2021. Data sources vary from census, UDISE database, AMB dashboard, or a combination of census and DISE data to arrive at calculations for out-of-school populations. Data sources were chosen based on the most updated available source within each state. Evidence Action has worked with GoI to set targets similar to how we've helped set targets for N…"
    C:G  entered values: C=5434534, D=7284616, E=3630580, F=2392578, G=1691140  fmt #,##0
[12] B="5-9 year olds in-school"
    C:G  entered values: C=4241481, D=4167545, E=3176789, F=968795, G=799576  fmt #,##0
[13] B="10-19 year olds in-school girls"
    C  =2251943+36923   <- as written in C13  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2288866
    D:E,G  entered values: D=2527577, E=1203401, G=540064  fmt #,##0
    F  =602153+47228   <- as written in F13  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=649381
[14] B="10-19 year olds in-school boys"
    C  =2149599+35244   <- as written in C14  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2184843
    D:E,G  entered values: D=2458390, E=1170461, G=574912  fmt #,##0
    F  =555201+43546   <- as written in F14  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=598747
[15] B="10-19 year old out-of-school (girls only)"
    C:G  entered values: C=587452, D=743617, E=2453941, F=12783, G=49276  fmt #,##0
[16] B="Total target population (public and out-of-school)"
    C:G  =SUM(C11:C15)   <- as written in C16  fmt #,##0
        values: C=14737176, D=17181745, E=11635172, F=4622284, G=3654968
[17] A="Target Populations: Private School"
[18] B="5-10 year olds in-school"
[19] B="11-19 year olds in-school girls"
[20] B="11-19 year olds in-school boys"
[21] B="Total Private School target population"
    C:F  =SUM(C18:C20)   <- as written in C21
        values: C=0, D=0, E=0, F=0
[22] A="Pregnancy Inputs"
[23] B="% of girls 10-19 who are pregnant" | H="This input used UN data from India (2015-2020) looking at the number of births by age group" | I="UN data 2015-2020"
    C:G  entered values: C=0.00954831, D=0.00954831, E=0.00954831, F=0.00954831, G=0.00954831  fmt 0.00%
[24] B="# of public in-school pregnant women 10-19" | I="Calculation"
    C:G  =C13*C23   <- as written in C24  fmt #,##0
        values: C=21854.80212, D=24134.08874, E=11490.4458, F=6200.491096, G=5156.698492
[25] B="# of private in-school pregnant women 10-19"
    C:F  =C19*C23   <- as written in C25  fmt #,##0
        values: C=0, D=0, E=0, F=0
[26] B="# of out-of-school pregnant women 10-19" | I="Calculation"
    C:G  =C15*C23   <- as written in C26  fmt #,##0
        values: C=5609.173806, D=7100.285637, E=23430.98939, F=122.0560467, G=470.5025236
[27] A="Baseline Coverage"
[28] B="Coverage 0-5s" | H="Baseline coverage as collected through coverage validation surveys conducted by Evidence Action in August 2019. No baseline data was collected for Haryana and Uttarakhand for the 0-5 age group, so the source for this data point is government AMB coverage reported data from Q4 of 2019-2020. For Haryana, the survey was planned for March 2020 but cancelled due to COVID; Uttarakhand was only added as …" | I="EA-IDi Baseline Report AMB dashboard data"
    C:F  entered values: C=0.435, D=0.321, E=0.036, F=0.449  fmt 0%
    G  entered values: G=0.001  fmt 0.00%
[29] B="Coverage in-school 10-19"
    C:G  entered values: C=0.285, D=0.299, E=0.156, F=0.313, G=0.278  fmt 0%
[30] B="Coverage out-of-school 10-19"
    C:G  entered values: C=0.312, D=0.493, E=0.129, F=0.01, G=0.16  fmt 0%
[31] A="Anemia Prevalence (%, all-cause)"
[32] B="0-5 year olds" | H="These are anemia prevalence rates as measured via the CNNS survey between 2016-2018"
    C:E,G  entered values: C=0.324, D=0.535, E=0.437, G=0.324  fmt 0%
    F  entered values: F=0.483  fmt 0.0%
    I  =HYPERLINK("https://docs.google.com/spreadsheets/d/1Rqfvybz-2n2b7dpYZyZ1l9nl4cfEOrqO2sN-HUKbOPo/edit#gid=0","CNNS data 2016-2018")   <- as written in I32
        values: I=CNNS data 2016-2018
[33] B="5-9 year olds"
    C:E,G  entered values: C=0.182, D=0.22, E=0.344, G=0.084  fmt 0%
    F  entered values: F=0.183  fmt 0.0%
[34] B="10-19 year old boys"
    C:E,G  entered values: C=0.112, D=0.154, E=0.163, G=0.12  fmt 0%
    F  entered values: F=0.217  fmt 0.0%
[35] B="10-19 year old girls"
    C:E,G  entered values: C=0.401, D=0.287, E=0.517, G=0.2  fmt 0%
    F  entered values: F=0.407  fmt 0.0%
[36] B="Low birth weight prevalence in newborns" | H="India-specific % of low-birth weight infants" | I="Bharati et al (2011)"
    C:E,G  entered values: C=0.2, D=0.2, E=0.2, G=0.2  fmt 0%
    F  entered values: F=0.2  fmt 0.0%
[37] A="Anemia Prevalence (#, all cause, targeted populations)"
[38] B="0-5 year olds" | I="Calculation"
    C:G  =C32*C11   <- as written in C38  fmt #,##0
        values: C=1760789.016, D=3897269.56, E=1586563.46, F=1155615.174, G=547929.36
[39] B="5-9 year olds"
    C:G  =C33*C12   <- as written in C39  fmt #,##0
        values: C=771949.542, D=916859.9, E=1092815.416, F=177289.485, G=67164.384
[40] B="10-19 year old boys"
    C:G  =C34*C14   <- as written in C40  fmt #,##0
        values: C=244702.416, D=378592.06, E=190785.143, F=129928.099, G=68989.44
[41] B="10-19 year old girls"
    C:G  =C35*(C15+C13)   <- as written in C41  fmt #,##0
        values: C=1153403.518, D=938832.678, E=1890845.814, F=269500.748, G=117868
[42] B="10-19 year olds total"
    C:G  =sum(C40:C41)   <- as written in C42  fmt #,##0
        values: C=1398105.934, D=1317424.738, E=2081630.957, F=399428.847, G=186857.44
[43] B="Total"
    C:G  =sum(C38:C41)   <- as written in C43  fmt #,##0
        values: C=3930844.492, D=6131554.198, E=4761009.833, F=1732333.506, G=801951.184
[44] A="Non-Anemic Iron Deficiency (NAID) Prevalence"
[45] B="0-5 year olds" | I="CNNS data 2016-2018 Internally-compiled datasheet here"
    C:G  entered values: C=0.18, D=0.121, E=0.032, F=0.163, G=0.212  fmt 0%
[46] B="5-9 year olds"
    C:G  entered values: C=0.26, D=0.17, E=0.03, F=0.25, G=0.14  fmt 0%
[47] B="10-19 year old boys"
    C:G  entered values: C=0.15, D=0.1, E=0.05, F=0.11, G=0.08  fmt 0%
[48] B="10-19 year old girls"
    C:G  entered values: C=0.2, D=0.16, E=0.04, F=0.14, G=0.15  fmt 0%
[49] A="Anemia Severity"
[50] B="0-5 year olds"
    I  =HYPERLINK("https://docs.google.com/spreadsheets/d/1Rqfvybz-2n2b7dpYZyZ1l9nl4cfEOrqO2sN-HUKbOPo/edit#gid=0","CNNS data 2016-2018")   <- as written in I50
        values: I=CNNS data 2016-2018
[51] B="Proportion mild"
    C:G  entered values: C=0.4705882353, D=0.4411214953, E=0.6933638444, F=0.4751037344, G=0.4  fmt 0%
[52] B="Proportion moderate"
    C:G  entered values: C=0.4953560372, D=0.5177570093, E=0.3020594966, F=0.479253112, G=0.44  fmt 0%
[53] B="Proportion severe"
    C:G  entered values: C=0.03405572755, D=0.04112149533, E=0.004576659039, F=0.04564315353, G=0.17  fmt 0%
[54] B="5-9 year olds"
[55] B="Proportion mild"
    C:G  entered values: C=0.4480874317, D=0.3954545455, E=0.4825581395, F=0.4153005464, G=0.64  fmt 0%
[56] B="Proportion moderate"
    C:G  entered values: C=0.5409836066, D=0.5090909091, E=0.511627907, F=0.5737704918, G=0.36  fmt 0%
[57] B="Proportion severe"
    C:G  entered values: C=0.01092896175, D=0.09545454545, E=0.005813953488, F=0.01092896175, G=0  fmt 0%
[58] B="10 to 19 year olds" | H="The CNNS data does not break down severity by gender. Given girls within the 10-19 age group have much higher prevalence than boys, it is likely that girls within this age group have a higher probability of severe anemia as opposed to mild or moderate. This data point, therefore, is on the conservative side as it is an average of severity across genders."
[59] B="Proportion mild"
    C:G  entered values: C=0.5538461538, D=0.6179245283, E=0.6568914956, F=0.5351170569, G=0.68  fmt 0%
[60] B="Proportion moderate"
    C:G  entered values: C=0.4192307692, D=0.358490566, E=0.2961876833, F=0.4314381271, G=0.32  fmt 0%
[61] B="Proportion severe"
    C:G  entered values: C=0.02692307692, D=0.02358490566, E=0.04692082111, F=0.03344481605, G=0  fmt 0%
[62] A="Neural Tube Defect Prevalence Inputs"
[63] B="Prevalence of spina bifida" | I="Blencowe et al, 2018"
    C:G  =15.3/10000   <- as written in C63
        values: C=0.00153, D=0.00153, E=0.00153, F=0.00153, G=0.00153
[64] B="Prevalence of anencephaly"
    C:G  =12.1/10000   <- as written in C64
        values: C=0.00121, D=0.00121, E=0.00121, F=0.00121, G=0.00121
[65] B="Prevalence of encephalocele"
    C:F  =3.8/10000   <- as written in C65
        values: C=0.00038, D=0.00038, E=0.00038, F=0.00038
    G  entered values: G=0.00038
[66] B="% of still birth NTDs"
    C:G  =9/31.2   <- as written in C66  fmt 0%
        values: C=0.2884615385, D=0.2884615385, E=0.2884615385, F=0.2884615385, G=0.2884615385
[67] B="% of terminated pregnancies as a result of NTDs"
    C:G  =3.2/31.2   <- as written in C67  fmt 0%
        values: C=0.1025641026, D=0.1025641026, E=0.1025641026, F=0.1025641026, G=0.1025641026
[68] B="% of live birth NTDs"
    C:G  =1-C66-C67   <- as written in C68  fmt 0%
        values: C=0.608974359, D=0.608974359, E=0.608974359, F=0.608974359, G=0.608974359
[69] A="Neural Tube Defect Mortality Inputs"
[70] B="Case fatality NO access to care" | I="Blencowe et al, 2018"
[71] B="Spina bifida"
    C:G  entered values: C=0.95, D=0.95, E=0.95, F=0.95, G=0.95  fmt 0%
[72] B="Anencephaly"
    C:G  entered values: C=1, D=1, E=1, F=1, G=1  fmt 0%
[73] B="Encephalocele"
    C:G  entered values: C=0.95, D=0.95, E=0.95, F=0.95, G=0.95  fmt 0%
[74] B="Case fatality WITH access to care:"
[75] B="Spina bifida"
    C:G  entered values: C=0.47, D=0.47, E=0.47, F=0.47, G=0.47  fmt 0%
[76] B="Anencephaly"
    C:G  entered values: C=1, D=1, E=1, F=1, G=1  fmt 0%
[77] B="Encephalocele"
    C:G  entered values: C=0.47, D=0.47, E=0.47, F=0.47, G=0.47  fmt 0%
[78] B="% With access to care for NTDs in India"
    C:G  entered values: C=0.16, D=0.16, E=0.16, F=0.16, G=0.16  fmt 0%
[79] A="Treatment Effectiveness"
[80] B="Decrease in non-anemic iron deficiency (NAID)" | I="De-Regil et al (2011); Table 1"
    C:G  entered values: C=0.76, D=0.76, E=0.76, F=0.76, G=0.76
[81] B="Decrease in anemia 0-5 year olds" | H="See Evidence Review for more details on the treatment effectiveness of IFA supplementation across different age groups and populations" | I="De-Regil et al (2011); Table 1"
    C:G  =1-0.43   <- as written in C81
        values: C=0.57, D=0.57, E=0.57, F=0.57, G=0.57
[82] B="Decrease in anemia 5-9 year olds" | I="De-Regil et al (2011); Table 1"
    C:G  =1-0.54   <- as written in C82
        values: C=0.46, D=0.46, E=0.46, F=0.46, G=0.46
[83] B="Decrease in anemia 10-19 year olds" | I="Fernandez-Gaxiola & De-Regil (2019)"
    C:G  =1-0.65   <- as written in C83
        values: C=0.35, D=0.35, E=0.35, F=0.35, G=0.35
[84] B="Decrease in anemia for pregnant women" | I="Peña-Rosas et al (2015);"
    C:G  =1-0.3   <- as written in C84
        values: C=0.7, D=0.7, E=0.7, F=0.7, G=0.7
[85] B="Decrease in low birth weight" | I="Peña-Rosas et al (2015); Peña-Rosas et al (2012)"
    C:G  =1-0.84   <- as written in C85
        values: C=0.16, D=0.16, E=0.16, F=0.16, G=0.16
[86] B="Decrease in neural tube defects" | I="De-Regil et al (2015); Norsworthy et al. (2004)"
    C:G  entered values: C=0.49, D=0.49, E=0.49, F=0.49, G=0.49
[87] A="Iron Deficiency Rates"
[88] B="0-5 year olds"
    C:G  entered values: C=0.44, D=0.46, E=0.14, F=0.59, G=0.512  fmt 0%
    I  =HYPERLINK("https://docs.google.com/spreadsheets/d/1Rqfvybz-2n2b7dpYZyZ1l9nl4cfEOrqO2sN-HUKbOPo/edit#gid=0","CNNS data 2016-2018")   <- as written in I88
        values: I=CNNS data 2016-2018
    H  EMPTY (no value, no formula)
[89] B="5-9 year olds"
    C:G  entered values: C=0.39, D=0.25, E=0.05, F=0.36, G=0.184  fmt 0%
[90] B="10 to 19 year old boys"
    C:G  entered values: C=0.04, D=0.06, E=0.01, F=0.1, G=0.03  fmt 0%
[91] B="10 to 19 year old girls"
    C:G  entered values: C=0.31, D=0.12, E=0.11, F=0.24, G=0.16  fmt 0%
[92] A="Are Iron Deficiency Rates Lower than Assumed Reduction in All-Cause Anemia?"
[93] B="0-5 year olds" | H="If answer is 'yes,' equations have been altered in model to utilize the iron deficiency rate rather than the all-cause anemia rate to create a 'cap' on the number of assumed cases averted. If the iron deficiency prevalence is higher than the all-cause anemia prevalence X treatment effectiveness, then a 'cap' is applied to assume that the maximum number of cases averted is the total number of iron …" | I="Calculation"
    C:G  =IF(C32*C81>C88,"Yes","No")   <- as written in C93
        values: C=No, D=No, E=Yes, F=No, G=No
[94] B="5-9 year olds"
    C:G  =IF(C33*C82>C89,"Yes","No")   <- as written in C94
        values: C=No, D=No, E=Yes, F=No, G=No
[95] B="10 to 19 year old boys"
    C:G  =IF(C34*C83>C90,"Yes","No")   <- as written in C95
        values: C=No, D=No, E=Yes, F=No, G=Yes
[96] B="10 to 19 year old girls"
    C:G  =IF(C35*C83>C91,"Yes","No")   <- as written in C96
        values: C=No, D=No, E=Yes, F=No, G=No
[97] A="DALY Inputs"
[98] B="DALY weight non-anemic iron deficiency (NAID)" | I="Mathers et al. (1999). The Burden of Disease and Injury in Australia"
    C:G  entered values: C=0.005, D=0.005, E=0.005, F=0.005, G=0.005
[99] B="DALY weight mild anemia" | I="GBD 2019"
    C:G  entered values: C=0.004, D=0.004, E=0.004, F=0.004, G=0.004
[100] B="DALY weight moderate anemia"
    C:G  entered values: C=0.052, D=0.052, E=0.052, F=0.052, G=0.052
[101] B="DALY weight severe anemia"
    C:G  entered values: C=0.149, D=0.149, E=0.149, F=0.149, G=0.149
[102] B="DALY weight low birth weight"
    C:G  entered values: C=0.106, D=0.106, E=0.106, F=0.106, G=0.106
[103] B="DALY weight spina bifida"
    C:G  entered values: C=0.593, D=0.593, E=0.593, F=0.593, G=0.593
[104] B="DALY weight anencephaly"
    C:G  entered values: C=0.85, D=0.85, E=0.85, F=0.85, G=0.85
[105] B="DALY weight encephalocele" | H="Assumed same disability weight as spina bifida based on methods from Dalziel et al (2008)" | I="Dalziel et al (2008)"
    C:G  entered values: C=0.593, D=0.593, E=0.593, F=0.593, G=0.593
[106] B="Life expectancy at birth" | H="India life expectancy at birth discounted using uniform age weights" | I="WHO standard life tables"
    C:G  entered values: C=29.04, D=29.04, E=29.04, F=29.04, G=29.04  fmt #,##0.00
[107] A="Drug Costs"
[108] B="Syrup (per bottle)" | G="tbc" | H="Unit drug costs were obtained from our program team in India. The unit cost listed here is per bottle (for syrups) and per tablet. Syrups are provided for the 0-5 age group. A full dose for a child <5 is 2 syrup bottles per year since bottles last 6 months and children >=5 consume 52 tablets per year based on weekly consumption. Pink tablets are provided for the 5-9 age group. Blue tablets are pro…"
    C:F  entered values: C=0.11, D=0.16, E=0.1, F=0.1  fmt "$"#,##0.00
[109] B="Pink tablet (per tablet)" | G="tbc"
    C:F  entered values: C=0.001857142857, D=0.002142857143, E=0.004285714286, F=0.002542857143  fmt "$"#,##0.000
[110] B="Blue tablet (per tablet)" | G="tbc"
    C:F  entered values: C=0.002714285714, D=0.002142857143, E=0.004285714286, F=0.002571428571  fmt "$"#,##0.000
```
