# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Overall" | C="Zambia" | D="Cameroon" | E="Notes"
[2] A="Cost-effectiveness as multiple of GD"
    B  =sumproduct(C2:D2,C6:D6)/sum(C6:D6)   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=29.04817878
    C:D  =C118   <- as written in C2  (pattern 2 of 2 in this row)  fmt #,###
        values: C=30.273944, D=27.9827803
[4] A="Budgets"
[5] A="Overall budget (in USD)" | E="Budgets from Evidence Action"
    B  =sum(C5:D5)   <- as written in B5  fmt "$"#,##0
        values: B=15153119
    C:D  entered values: C=7046249, D=8106870  fmt "$"#,##0
[6] A="Annual budget (in USD)" | E="Annual budget over period of grant"
    B  =sum(C6:D6)   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3030623.8
    C:D  =C5/5   <- as written in C6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1409249.8, D=1621374
[8] A="Assumptions"
[9] A="Attendance and baseline screening rates"
[10] A="Number of pregnant women annually"
    C:D  entered values: C=786691, D=943796  fmt #,##0
[11] A="Antenatal care (ANC) attendance rate - at least one visit"
    C:D  entered values: C=0.969, D=0.87  fmt 0%
[12] A="Among those who attend at least 1 ANC visit, % of pregnant women who attend before the 3rd trimester"
    C  =37%+48%   <- as written in C12  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.85
    D  =41.3%+35%   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.763
[13] A="Current syphilis screening rate"
    C  =average(56.3%,54.1%,47.6%)   <- as written in C13  fmt 0%
        values: C=0.5266666667
    D  entered values: D=0.498  fmt 0%
[14] A="HIV screening rate"
    C:D  entered values: C=0.816, D=0.864  fmt 0%
[15] A="Number of syphilis screenings as percentage of projected HIV screenings once program is fully ramped up" | E="Guess. Because program is replacing HIV tests that women receive during ANC with dual HIV/syphilis tests, we expect syphilis screening rate to reach similar or slightly lower levels as HIV screening rates among ANC goers. We guess a lower percentage in Nigeria because we think the implementation barriers are higher in Nigeria, based on the results of Evidence Action's scoping visits."
    C:D  entered values: C=0.95, D=0.95  fmt 0%
[17] A="Target screening rates"
[18] A="Number of pregnant women targeted annually"
    C:D  =C10*C11*C12   <- as written in C18  fmt #,##0
        values: C=647958.0422, D=626501.2228
[19] A="Syphilis screening rate at full scale if dual test is adopted"
    C:D  =C14*C15   <- as written in C19  fmt 0.00%
        values: C=0.7752, D=0.8208
[20] A="Average screening rate over scale-up period - intervention" | E="Assume screening rate is increased linearly over grant period as more health workers are trained in the use of dual HIV/syphilis tests"
    C:D  =AVERAGE(C$13,C$19)   <- as written in C20  fmt 0.00%
        values: C=0.6509333333, D=0.6594
[21] A="Average screening rate over scale-up period - counterfactual" | E="Assume same screening rate with and without NGO support, conditional on scale-up. Main benefits to NGO support come from increasing likelihood of scale-up happening (and thus expected screening rates), and increasing treatment rates."
    C:D  =AVERAGE(C$13,C$19)   <- as written in C21  fmt 0.00%
        values: C=0.6509333333, D=0.6594
[23] A="Treatment rates"
[24] A="Treatment rate among those who test positive - intervention" | E="Guess. Assume immediate increase in treatment rate due to NGO support. Because of various implementation barriers (in particular, supply chain challenges), we guess that the increase will be relatively modest."
    C:D  entered values: C=0.7, D=0.6  fmt 0%
[25] A="Treatment rate among those who test positive - counterfactual" | E="Guess based on current treatment rate estimates from Cameroon (see cell note for Cameroon estimate), which I think are the best available treatment rate estimates among these countries."
    C  entered values: C=0.45  fmt 0%
    D  =average(63.7%,51.1%,34.6%,27.8%)   <- as written in D25  fmt 0%
        values: D=0.443
[27] A="Prevalence"
[28] A="Prevalence of active syphilis among ANC attendees" [note] | E="We expect benefits to be concentrated in cases where the syphilis infection is active. In "Treatment effects," we have adjusted the treatment effects found in the literature by the accuracy of the tests used in the literature in identifying active syphilis cases."
    C:D  entered values: C=0.03, D=0.0455  fmt 0.00%
[29] A="Percent of reactive treponemal tests that are "probable active syphilis"" | E="Proportion of pregnant women reactive in one syphilis test type that were likely reactive in a second confirmatory test." [note]
    C:D  entered values: C=0.536, D=0.536  fmt 0.0%
[30] A="Total prevalence of active and latent maternal syphilis among women attending ANC" | E="Calculation. This is to estimate the number of women who will test positive and thus be given treatment, whether or not they have active infections. Only factors into costs. Right now not used because costs are based on headline budget estimates rather than calculated per test and treatment performed."
    C:D  =C28/C29   <- as written in C30  fmt 0.00%
        values: C=0.05597014925, D=0.0848880597
[32] A="Assumptions about intervention and counterfactual scenarios"
[33] A="Percent chance that dual test is successfully adopted in intervention scenario" | E="Successful scale-up in each country depends on dual tests being integrated into national (or state, in the case of Nigeria) policy guidelines, all key country stakeholders being bought in, and capacity on the part of the MoH in conducting the dual test trainings. There's also some chance of partial scale-up but very low screening or treatment coverage due to supply chain issues and other facility-…"
    C:D  entered values: C=0.8, D=0.7  fmt 0%
[34] A="Percent chance that dual test would have been adopted by government in counterfactual" | E="There appears to be fairly strong interest from key stakeholders in these geographies to integrate dual testing into routine antenatal care; for example, the Nigeria federal government has procured ~2.4 million dual tests, but without much of a plan or coordinated effort to distribute them where they need to go and provide training for syphilis testing and treatment. It's possible that the governm…"
    C:D  entered values: C=0.5, D=0.4  fmt 0%
[35] A="Percent chance that program is sustained after scale-up, conditional on successful dual test adoption" | E="Our guess is that dual tests are a relatively simple program to maintain, since it will be leveraging existing HIV investments/infrastructure, and HIV testing has remained consistently fairly high in these contexts. However, there's some chance that dual tests won't be properly integrated into the routine health system (e.g. if the Global Fund continues to procure HIV tests rather than dual tests …"
    C:D  entered values: C=0.7, D=0.7  fmt 0%
[36] A="Number of years later that program would have been scaled up in counterfactual, conditional on program being scaled in counterfactual" | E="See note in previous row. These geographies have demonstrated interest in dual tests, and if the governments were to successfully scale-up the program without NGO support, Evidence Action may only be speeding up the program by a relatively short period of time."
    C:D  entered values: C=1, D=1  fmt #,##0
[37] A="Number of years beyond grant period that we're modeling impact" | E="Assumption. Consistent with other technical assistance CEAs (IPTi, maternal syphilis in Liberia)"
    C:D  entered values: C=5, D=5  fmt #,##0
[39] A="Number screened and treated - intervention scenario"
[40] A="Number of women screened and treated over grant period"
[41] A="Duration of scale-up/grant period in years" | E="Assume same as Liberia grant for now. Grant period may differ across countries."
    C:D  entered values: C=5, D=5  fmt #,##0
[42] A="Total number of women screened over scale-up period, conditional on successful dual test adoption"
    C:D  =C$18*C$20*C41   <- as written in C42  fmt #,##0
        values: C=2108887.441, D=2065574.531
[43] A="Total number of women screened over scale-up period, if dual test adoption fails"
    C:D  =C$18*C$13*C41   <- as written in C43  fmt #,##0
        values: C=1706289.511, D=1559988.045
[44] A="Expected number of women screened over scale-up period"
    C:D  =C$33*C42+(1-C$33)*C43   <- as written in C44  fmt #,##0
        values: C=2028367.855, D=1913898.585
[45] A="Expected number of women treated over scale-up period"
    C:D  =C$24*C$28*C44   <- as written in C45  fmt #,##0
        values: C=42595.72496, D=52249.43138
[47] A="Benefits in the five years after the grant period"
[48] A="Annual total number of women screened once dual test is adopted"
    C:D  =C$18*C$19   <- as written in C48  fmt #,##0
        values: C=502297.0743, D=514232.2036
[49] A="Annual total number of women screened, if dual test isn't adopted"
    C:D  =C$13*C$18   <- as written in C49  fmt #,##0
        values: C=341257.9022, D=311997.6089
[50] A="Expected number of women screened beyond grant period (years 6-10)"
    C:D  =C$41*(C$33*C$35*C48 + (1-C$33)*C49)   <- as written in C50  fmt #,##0
        values: C=1747689.71, D=1727865.312
[51] A="Expected number of women treated beyond grant period (years 6-10)" | E="Assume that even if dual test fails to be adopted, Evidence Action's support will lead to an increase in the treatment rate among women who are still screened, and that that increase in treatment rate lasts beyond the period of the grant."
    C:D  =C$24*C$28*C50   <- as written in C51  fmt #,##0
        values: C=36701.48391, D=47170.72303
[53] A="Total expected number of women screened in intervention scenario"
    C:D  =C44+C50   <- as written in C53  fmt #,##0
        values: C=3776057.565, D=3641763.898
[54] A="Total expected number of women treated in intervention scenario"
    C:D  =C45+C51   <- as written in C54  fmt #,##0
        values: C=79297.20887, D=99420.15441
[56] A="Number screened and treated - counterfactual scenario"
[57] A="Number of women screened and treated over scale-up period"
[58] A="Duration of counterfactual scale-up period" | E="Assume same speed of scale-up as in intervention scenario"
    C:D  =C41   <- as written in C58  fmt #,##0
        values: C=5, D=5
[59] A="Total number of women screened over scale-up period, conditional on successful dual test adoption"
    C:D  =C$18*C$21*C58   <- as written in C59  fmt #,##0
        values: C=2108887.441, D=2065574.531
[60] A="Total number of women screened over scale-up period, if dual test isn't adopted in counterfactual"
    C:D  =C$18*C$13*C58   <- as written in C60  fmt #,##0
        values: C=1706289.511, D=1559988.045
[61] A="Expected number of women screened over scale-up period"
    C:D  =C$34*C59+(1-C$34)*C60   <- as written in C61  fmt #,##0
        values: C=1907588.476, D=1762222.639
[62] A="Expected number of women treated over scale-up period"
    C:D  =C$25*C$28*C61   <- as written in C62  fmt #,##0
        values: C=25752.44443, D=35520.24063
[64] A="Benefits beyond scale-up period"
[65] A="Number of years of benefits beyond scale-up period" | E="The more years it would take to scale the program in the counterfactual scenario relative to the intervention scenario, the fewer years of benefits in the counterfactual we model here"
    C:D  =C37-C36   <- as written in C65  fmt #,##0
        values: C=4, D=4
[66] A="Annual total number of women screened once dual test is adopted"
    C:D  =C$18*C$19   <- as written in C66  fmt #,##0
        values: C=502297.0743, D=514232.2036
[67] A="Annual total number of women screened beyond scale-up period, if dual test adoption fails"
    C:D  =C$18*C$13   <- as written in C67  fmt #,##0
        values: C=341257.9022, D=311997.6089
[68] A="Expected number of women screened beyond scale-up period"
    C:D  =C$65*(C$34*C$35*C66 + (1-C$34)*C67)   <- as written in C68  fmt #,##0
        values: C=1385731.708, D=1324734.33
[69] A="Expected number of women treated beyond scale-up period"
    C:D  =C68*C$25*C$28   <- as written in C69  fmt #,##0
        values: C=18707.37806, D=26702.00751
[71] A="Total expected number of women screened in counterfactual scenario"
    C:D  =C61+C68   <- as written in C71  fmt #,##0
        values: C=3293320.184, D=3086956.969
[72] A="Total expected number of women treated in counterfactual scenario"
    C:D  =C62+C69   <- as written in C72  fmt #,##0
        values: C=44459.82249, D=62222.24814
[74] A="Additional women screened and treated due to grant"
[75] A="Increase in total number of women screened in intervention scenario relative to counterfactual"
    C:D  =C53-C71   <- as written in C75  fmt #,##0
        values: C=482737.3808, D=554806.9288
[76] A="Increase in total number of women treated in intervention scenario relative to counterfactual"
    C:D  =C54-C72   <- as written in C76  fmt #,##0
        values: C=34837.38638, D=37197.90626
[77] A="Intuition check - increase in number of women screened due to intervention as a proportion of annual women eligible to be screened" [note]
    C:D  =C75/(C10)   <- as written in C77  fmt #,##0.0
        values: C=0.613630232, D=0.5878462388
[78] A="Intuition check - increase in number of women treated due to intervention as a proportion of women eligible to be treated annually" [note]
    C:D  =C76/(C10*C28)   <- as written in C78  fmt #,##0.0
        values: C=1.47611478, D=0.8662215155
[80] A="Benefits of increased treatment"
[81] A="Pregnancy outcomes"
[82] A="Benefits of subsequent pregnancies as proportion of current pregnancies" [note]
    C:D  entered values: C=0.33, D=0.33  fmt #,##0.00
[83] A="Stillbirths and miscarriages averted"
    C:D  =C$76*'Treatment effects'!$C30*'Treatment effects'!$C36*(1+C$82)   <- as written in C83  fmt #,###
        values: C=10263.17921, D=10958.59414
[84] A="Neonatal deaths averted"
    C:D  =C$76*'Treatment effects'!$C31*'Treatment effects'!$C37*(1+C$82)   <- as written in C84  fmt #,###
        values: C=4810.865256, D=5136.841004
[85] A="Congenital syphilis averted"
    C:D  =C$76*'Treatment effects'!$C32*'Treatment effects'!$C38*(1+C$82)   <- as written in C85  fmt #,###
        values: C=12083.42117, D=12902.17249
[86] A="Low birth weight averted"
    C:D  =C$76*'Treatment effects'!$C33*'Treatment effects'!$C39*(1+C$82)   <- as written in C86  fmt #,###
        values: C=3786.111844, D=4042.652107
[88] A="Moral weights"
[89] A="Units of value - averting stillbirth or miscarriage"
    C:D  entered values: C=21, D=21
[90] A="Units of value - averting neonatal death"
    C:D  entered values: C=84, D=84
[91] A="Units of value - averting congenital syphilis"
    C:D  entered values: C=10, D=10
[92] A="Units of value - averting low birth weight"
    C:D  entered values: C=3, D=3
[94] A="Total value generated, before leverage"
    C:D  =sumproduct(C83:C86,C89:C92)   <- as written in C94  fmt #,###
        values: C=751831.9922, D=802774.8025
[96] A="Costs"
[97] A="Costs of medical commodities"
[98] A="Cost of HIV test (US Dollars)" [note]
    C:D  entered values: C=0.8, D=0.8  fmt "$"#,##0.00
[99] A="Cost of dual rapid test (US Dollars)" [note]
    C:D  entered values: C=0.95, D=0.95  fmt "$"#,##0.00
[100] A="Cost of dual rapid test attributable to syphilis (US Dollars)"
    C:D  =C99-C98   <- as written in C100  fmt "$"#,##0.00
        values: C=0.15, D=0.15
[102] A="Costs to all actors over entire grant"
[103] A="Costs to Evidence Action"
    C:D  =C5   <- as written in C103  fmt "$"#,##0
        values: C=7046249, D=8106870
[104] A="Cost to Evidence Action per additional woman tested"
    C:D  =C103/C75   <- as written in C104  fmt "$"#,##0.00
        values: C=14.5964437, D=14.61205616
[105] A="Additional costs to Global Fund/PEPFAR" [note]
    C:D  =C75*C100   <- as written in C105  fmt "$"#,##0
        values: C=72410.60713, D=83221.03932
[106] A="Additional costs to other partners (guess)" | E="Assume additional costs to partners are similar to costs to Evidence Action over grant period."
    C:D  =C103   <- as written in C106  fmt "$"#,##0
        values: C=7046249, D=8106870
[108] A="Value generated"
[109] A="Counterfactual units of value of Global Fund/PEPFAR spending per $100k" | E="We assume the counterfactual value of PEPFAR spending is the same as the Global Fund."
    C:D  =0.0177*100000   <- as written in C109  fmt #,###
        values: C=1770, D=1770
[110] A="Counterfactual value of spending of government per $100k" | E="We assume the same counterfactual value of government spending as we do with malaria, vitamin A supplementation, and immunization programs."
    C:D  =0.0051*100000   <- as written in C110  fmt #,###
        values: C=510, D=510
[111] A="Total counterfactual value of spending from the Global Fund/PEPFAR"
    C:D  =C109*(-C105/100000)   <- as written in C111  fmt #,###
        values: C=-1281.667746, D=-1473.012396
[112] A="Total counterfactual value of spending from other partners" | E="Assume same counterfactual value of spending of other partners (including govt, local NGOs) as govt"
    C:D  =C110*(-C106/100000)   <- as written in C112  fmt #,###
        values: C=-35935.8699, D=-41345.037
[113] A="Total value generated, after leverage"
    C:D  =C94+(C111+C112)   <- as written in C113  fmt #,###
        values: C=714614.4545, D=759956.7531
[115] A="Cost-effectiveness"
[116] A="GiveDirectly units of value per 100K" | E="From GiveWell top charities cost-effectiveness analysis"
    C:D  entered values: C=335, D=335
[117] A="Evidence Action units of value per 100K"
    C:D  =C113*(100000/C103)   <- as written in C117  fmt #,###
        values: C=10141.77124, D=9374.2314
[118] A="Cost-effectiveness as multiple of unconditional cash transfers"
    C:D  =C117/C116   <- as written in C118  fmt #,###
        values: C=30.273944, D=27.9827803
[120] A="Total lives saved (including miscarriages, stillbirths, and neonatal deaths)"
    B  =sum(C120:D120)   <- as written in B120  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=31169.47961
    C:D  =C83+C84   <- as written in C120  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=15074.04447, D=16095.43515
[121] A="Total cost to all actors"
    B  =sum(C121:D121)   <- as written in B121  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=30461869.65
    C:D  =C103+C105+C106   <- as written in C121  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=14164908.61, D=16296961.04
[122] A="Cost per life saved"
    B:D  =B121/B120   <- as written in B122  fmt "$"#,##0
        values: B=977.2979858, C=939.6886573, D=1012.520686
[124] A="For reference:"
[125] A="Percentage of benefits coming from averting:"
[126] A="Stillbirths"
    B  =C83*C89/sumproduct(C$83:C$86,C$89:C$92)   <- as written in B126  fmt 0%
        values: B=0.2866687847
[127] A="Neonatal deaths"
    B  =C84*C90/sumproduct(C$83:C$86,C$89:C$92)   <- as written in B127  fmt 0%
        values: B=0.5375039712
[128] A="Congenital syphilis"
    B  =C85*C91/sumproduct(C$83:C$86,C$89:C$92)   <- as written in B128  fmt 0%
        values: B=0.1607196993
[129] A="Low birth weight"
    B  =C86*C92/sumproduct(C$83:C$86,C$89:C$92)   <- as written in B129  fmt 0%
        values: B=0.01510754484
```
