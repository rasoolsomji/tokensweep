# Assumptions

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Pessimistic" | C="Best guess" | D="Optimistic" | E="Notes"
[2] E="Assumptions that change between scenarios are highlighted in blue."
[4] A="Baseline number of women getting screened"
[5] A="Number of pregnant women"
[6] A="Number of pregnant women in 2019" | E="This is based on data from the Liberian government, which is not public. We haven't found an independent, reliable source for this estimate." [note]
    B  entered values: B=218479  fmt #,##0
    C:D  =$B6   <- as written in C6  fmt #,##0
        values: C=218479, D=218479
[7] A="Percent change in number of women pregnant year over year" | E="Estimate from Evidence Action. We have not independently verified this estimate." [note]
    B  entered values: B=0.021  fmt 0.0%
    C:D  =$B7   <- as written in C7  fmt 0.0%
        values: C=0.021, D=0.021
[9] A="Antenatal care attendance"
[10] A="Antenatal care (ANC) attendance rate (at least one visit)" | E="This is used to calculate the number of women who get screened for syphilis in the counterfactual." [note]
    B  entered values: B=0.98  fmt 0%
    C:D  =$B$10   <- as written in C10  fmt 0%
        values: C=0.98, D=0.98
[11] A="Among those who attend at least 1 ANC visit, % of pregnant women who attend before the 3rd trimester" | E="Calculation based on the number and timing of prenatal visits." [note]
    B  =(66.6+24.1)/(100-2.4-0.5)   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9340885685
    C:D  =$B$11   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9340885685, D=0.9340885685
[12] A="Number of pregnant women attending at least 1 ANC visit in 2019" | E="Calculation."
    B:D  =B6*B10   <- as written in B12  fmt #,###
        values: B=214109.42, C=214109.42, D=214109.42
[14] A="HIV screening rates"
[15] A="Number of pregnant women in all ANC clinics who get screened for HIV, 2019" | E="This is based on data from the Liberian government, which is not public. We haven't found an independent, reliable source for this estimate." [note]
    B  entered values: B=161051  fmt #,##0
    C:D  =$B15   <- as written in C15  fmt #,##0
        values: C=161051, D=161051
[16] A="Percent change in number of women getting screened for HIV each year" | E="Assuming counterfactual HIV screening grows at the same rate as pregnancy in Liberia."
    B  =B7   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.021
    C:D  =$B$16   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.021, D=0.021
[18] A="Baseline syphilis screening rates"
[19] A="Baseline percent of antenatal care attendees who are screened for syphilis" | E="Percent of women attending antenatal care that were screened for syphilis in 2019." [note]
    B  entered values: B=0.076  fmt 0.0%
    C:D  =$B19   <- as written in C19  fmt 0.0%
        values: C=0.076, D=0.076
[20] A="Counterfactual percentage point increase in screening rate each year before scale-up" | E="Assumption."
    B  entered values: B=0.02  fmt 0%
    C:D  =$B20   <- as written in C20  fmt 0%
        values: C=0.02, D=0.02
[22] A="Screening and treatment rates from intervention"
[23] A="Rate of ramp up of syphilis screening"
[24] A="Year of program in which full scale-up will be achieved" | E="Modeling how many years it will take to replace all HIV tests with dual HIV/syphilis tests, including the first year of the program." [note]
    B:D  entered values: B=3, C=3, D=3
[25] A="Number of syphilis screenings as percentage of projected HIV screenings once program is fully ramped up" | E="Assumption. Discount for the complexity of having parallel supplies of single HIV and dual tests."
    B:D  entered values: B=0.95, C=0.95, D=0.95  fmt 0%
[26] A="Syphilis screening rate in program's first year" | E="Assumption for syphilis screening coverage achieved in first year."
    B:D  entered values: B=0.3, C=0.3, D=0.3  fmt 0%
[27] A="Percentage increase in number of syphilis screenings each year" | E="This depends on the three rows above."
    B:D  =(B25/B26)^(1/(B24-1))-100%   <- as written in B27  fmt 0%
        values: B=0.779513042, C=0.779513042, D=0.779513042
[28] A="Number of years Evidence Action will cover operations and training before passing off to government" | E="Based on our conversations with Evidence Action."
    B:D  entered values: B=5, C=5, D=5
[29] A="Speedup of implementation from counterfactual (in years)" | E="Assuming that in the counterfactual, the switch to dual tests would have happened anyway, just a few years later."
    B:D  entered values: B=3, C=5, D=7
[31] A="Treatment rate"
[32] A="Percentage of patients testing positive for syphilis who are then treated - first year of program" | E="Based on BPG stockout rates and likely gaps in provider adherence to treatment protocols." [note]
    B:D  entered values: B=0.3, C=0.4, D=0.6  fmt 0%
[33] A="Annual percentage point increase in treatment rate in counterfactual" | E="Assumption. We expect that in the counterfactual, the government would scale up the program with lower coverage and quality than Evidence Action would."
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[34] A="Annual percentage point increase in treatment rate with Evidence Action's support" | E="Annual growth rate of 7% is from Evidence Action's CEA. Others are guesses."
    B:D  entered values: B=0, C=0.03, D=0.07  fmt 0%
[35] A="Number of years treatment rate will grow" | E="Assuming treatment rate will only grow while Evidence Action is providing in-country support."
    B:D  entered values: B=5, C=5, D=3
[37] A="Prevalence of active and latent infections"
[38] A="Prevalence of syphilis among ANC attendees"
[39] A="Percent of reactive treponemal tests that are "probable active syphilis"" | E="Proportion of pregnant women reactive in one syphilis test type that were likely reactive in a second confirmatory test." [note]
    B  entered values: B=0.536  fmt 0.0%
    C:D  =$B39   <- as written in C39  fmt 0.0%
        values: C=0.536, D=0.536
[40] A="Prevalence of active maternal syphilis among women attending ANC" | E="Percent of women attending ANC with active syphilis. We've modeled the benefits to current pregnancies as coming entirely from women with active syphilis infections." [note]
    B:D  entered values: B=0.0223, C=0.0223, D=0.0223  fmt 0.00%
[41] A="Prevalence of latent or treated maternal syphilis among women attending ANC" | E="Calculation."
    B:D  =B40*(1-B39)/B39   <- as written in B41  fmt 0.00%
        values: B=0.01930447761, C=0.01930447761, D=0.01930447761
[42] A="Total prevalence of active and latent maternal syphilis among women attending ANC" | E="Calculation. This is to estimate the number of women who will test positive and thus be given treatment, whether or not they have active infections. Only factors into costs."
    B:D  =B40+B41   <- as written in B42  fmt 0.00%
        values: B=0.04160447761, C=0.04160447761, D=0.04160447761
[44] A="Performance of non-treponemal tests"
[45] A="Percent of reactive non-treponemal tests that are "probable active syphilis"" | E="Proportion of pregnant women reactive in one syphilis test type that were likely reactive in a second confirmatory test." [note]
    B  entered values: B=0.522  fmt 0.0%
    C:D  =$B$45   <- as written in C45  fmt 0.0%
        values: C=0.522, D=0.522
[46] A="Adjustment for performance of tests used in evidence base on adverse outcomes of maternal syphilis" | E="The evidence base used syphilis tests with different diagnostic performance than the dual HIV/syphilis tests. Test performance affects treatment effectiveness on those who test positive, so we adjust for that here." [note]
    B:D  =average(B45,100%)   <- as written in B46  fmt 0.0%
        values: B=0.761, C=0.761, D=0.761
[48] A="Subsequent pregnancies"
[49] A="Percentage chance that next pregnancy would also have been in the active stage of the syphilis infection in the counterfactual" | E="Assumption based on the percentage of people whose syphilis infections relapse into a recurrent active infection." [note]
    B:D  entered values: B=0.24, C=0.24, D=0.24  fmt 0%
[50] A="Ratio of mother-to-child transmission risk in early latent vs. active stage of infection" | E="Guess. There doesn't seem to be good evidence on this." [note]
    B  entered values: B=0.25
    C:D  =$B$50   <- as written in C50
        values: C=0.25, D=0.25
[51] A="Fertility rate in Liberia" | E="Fertility rate for Liberia in 2018 according to data from the World Bank."
    B:D  entered values: B=4.32, C=4.32, D=4.32
[52] A="Proportion of pregnant women who will have at least one other pregnancy" | E="Guess based on fertility rate." [note]
    B:D  =1-(1/B51)   <- as written in B52  fmt #,##0.00
        values: B=0.7685185185, C=0.7685185185, D=0.7685185185
[53] A="Effective average number of subsequent counterfactually impacted pregnancies among women treated in clinic where current infection is active" | E="Calculation." [note]
    B:D  =B52*(B49+(1-B49)*B50)   <- as written in B53  fmt #,##0.00
        values: B=0.330462963, C=0.330462963, D=0.330462963
[55] A="Discounting"
[56] A="Discount rate for benefits in first 10 years" | E="See here for our reasoning for not discounting the benefits."
    B:D  entered values: B=0, C=0, D=0  fmt 0%
[58] A="Costs"
[59] A="Costs of medical commodities"
[60] A="Cost of HIV test (US Dollars)" | E="Commodity costs that were shared by the supply chain manager at Liberia's NACP." [note]
    B  entered values: B=0.8  fmt "$"#,##0.00
    C:D  =$B60   <- as written in C60  fmt "$"#,##0.00
        values: C=0.8, D=0.8
[61] A="Cost of dual rapid test (US Dollars)" | E="Commodity costs that were shared by the supply chain manager at Liberia's NACP." [note]
    B  entered values: B=1.5  fmt "$"#,##0.00
    C:D  =$B61   <- as written in C61  fmt "$"#,##0.00
        values: C=1.5, D=1.5
[62] A="Cost of dual rapid test attributable to syphilis (USD)" | E="Calculation of the marginal cost of dual HIV/syphilis tests above the cost of HIV single tests."
    B:D  =B61-B60   <- as written in B62  fmt "$"#,##0.00
        values: B=0.7, C=0.7, D=0.7
[63] A="Proportion of costs to the Global Fund procuring HIV tests that would be saved by Evidence Action procuring dual HIV/syphilis tests" | E="Assumption. If Evidence Action procures dual HIV/syphilis tests, not as many HIV tests would be needed and ultimately purchased from the Global Fund."
    B  entered values: B=0.5  fmt 0%
    C:D  =$B63   <- as written in C63  fmt 0%
        values: C=0.5, D=0.5
[64] A="Cost of Benzathine penicillin-G (US Dollars)" | E="Commodity costs that were shared by the supply chain manager at Liberia's NACP." [note]
    B  entered values: B=0.16  fmt "$"#,##0.00
    C:D  =$B64   <- as written in C64  fmt "$"#,##0.00
        values: C=0.16, D=0.16
[65] A="Assumed costs of procurement, supply management, and wastage of commodities, as percentage of cost of commodities" | E="Evidence Action included a 1.3 adjustment for procurement and supply management to the costs of the commodities that will actually be used."
    B:D  entered values: B=0.3, C=0.3, D=0.3  fmt 0%
[67] A="Leverage and funging"
[68] A="Years before Global Fund covers all medical commodity costs" | E="Different scenarios of whether the Global Fund covers procurement for tests and treatment."
    B:D  entered values: B=10, C=3, D=0
```
