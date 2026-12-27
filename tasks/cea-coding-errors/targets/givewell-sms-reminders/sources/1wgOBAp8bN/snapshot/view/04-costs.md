# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A:D  ='CEA Main'!A1   <- as written in A1
        values: A=Main calculations, B=High coverage districts, C=Low coverage districts, D=Notes
[2] D="Set in "CEA Main" tab. Do not adjust values in this spreadsheet."
    A:C  ='CEA Main'!A6   <- as written in A2
        values: A=Incentive amount per visit (USD, grant p…, B=0, C=0.9060955519
[3] A="Percent of cohort in each group" | D="Set in "CEA Main" tab. Do not adjust values in this spreadsheet."
    B:C  ='CEA Main'!B5   <- as written in B3  fmt 0%
        values: B=0.5216718776, C=0.4783281224
[5] A="Incentive costs"
[6] A="Transaction charges" | D="IRD budget shared February 7, 2024 (detailed budget unpublished) shows 15% cost of transaction and 4% withholding tax, in addition to 5% indirect cost (included below)."
    B  =15%+4%   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.19
    C  =B6   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.19
[7] A="Charges per transaction" | D="Calculation"
    B:C  =B6*B2   <- as written in B7  fmt "$"#,##0.00
        values: B=0, C=0.1721581549
[8] A="Indirect costs on incentives" | D="IRD budget shared February 7, 2024 (detailed budget unpublished) shows 15% cost of transaction and 4% withholding tax, in addition to 5% indirect cost (included below)."
    B  entered values: B=0.05  fmt 0%
    C  =$B8   <- as written in C8  fmt 0%
        values: C=0.05
[9] A="Encashment rate, i.e., percent who redeem incentive" | D="Encashment rate for mobile top-ups is assumed to be 100%."
    B  entered values: B=1  fmt 0%
    C  =$B9   <- as written in C9  fmt 0%
        values: C=1
[10] A="Percent of transfers "wasted" due to fraud" | D="This is a rough guess based on information shared by IRD on its anti-fraud checks."
    B  entered values: B=0.05  fmt 0%
    C  =$B10   <- as written in C10  fmt 0%
        values: C=0.05
[11] A="Total incentive cost per visit" | D="Calculation."
    B:C  =(B2+B7)*(1+B10)*B9*(1+B8)   <- as written in B11  fmt "$"#,##0.00
        values: B=0, C=1.188774712
[12] A="Number of visits possible" | D="Birth, 6 weeks, 10 weeks, 14 weeks, 9 months, 15 months"
    B  entered values: B=6  fmt #,##0
    C  =$B$12   <- as written in C12  fmt #,##0
        values: C=6
[13] A="Percent of visits completed by those eligible for program" | D="Calculation. This is unweighted vaccination rate across sequence."
    B:C  =average('Effect size - mCCTs'!B65:B70)   <- as written in B13  fmt 0%
        values: B=0.5959546667, C=0.5321367731
[14] A="Average number of visits completed" | D="Calculation"
    B:C  =B12*B13   <- as written in B14  fmt #,##0.00
        values: B=3.575728, C=3.192820639
[15] A="Total incentive costs for each eligible infant" | D="Calculation"
    B:C  =B11*B14   <- as written in B15  fmt "$"#,##0.00
        values: B=0, C=3.795544434
[17] A="Additional (non-incentive) costs"
[18] A="Additional costs (phones and laptops)" | D="IRD, Budget for mCCT scale-up (Sindh low-coverage districts)"
    B  entered values: B=987271  fmt "$"#,##0
    C  =$B$18   <- as written in C18  fmt "$"#,##0
        values: C=987271
[19] A="Total (non-incentive) costs to run ZM with mCCTs in Sindh, Oct 25 - Sep 27" | D="IRD, Budget for mCCT scale-up (Sindh low-coverage districts)"
    B  =SUM(3767392,4004694)   <- as written in B19  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=7772086
    C  =B19   <- as written in C19  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=7772086
[20] A="Total (non-incentive) costs to run ZM with mCCTs in Sindh, Oct 25 - Sep 27" | D="This assumes that equipment costs would be spread over 3 years total (only 2 of which are covered in this grant period)"
    B  =B19+B18*(2/3)   <- as written in B20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=8430266.667
    C  =B20   <- as written in C20  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=8430266.667
[21] A="Percent of non-incentive costs due to ZM" | D="This is a rough guess." [note]
    B  entered values: B=0.6  fmt 0%
    C  =B21   <- as written in C21  fmt 0%
        values: C=0.6
[22] A="Total annual (non-incentive) costs to run ZM in Sindh" | D="Calculation"
    B:C  =B21*B20   <- as written in B22  fmt "$"#,##0
        values: B=5058160, C=5058160
[23] A="Total annual (non-incentive) costs to run mCCTs in Sindh" | D="Calculation"
    B:C  =(1-B21)*B20   <- as written in B23  fmt "$"#,##0
        values: B=3372106.667, C=3372106.667
[24] A="Infants enrolled in ZM, Oct 25 - Sep 27" | D="IRD informed us there were 1,526,351 new enrollments in ZM in non-mCCT districts and 543,215 new enrollments in the 7 mCCT districts, from October 2022-September 2023. Based on unpublished estimates from IRD, we assume a 3.1% annual population growth rate."
    B  =SUM(1526351*1.031^3,1526351*1.031^4)   <- as written in B24  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3397350.344
    C  =SUM(543215*(1.031)^3,543215*(1.031)^4)   <- as written in C24  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1209087.338
[25] A="Percent of infants enrolled in ZM that are eligible for SMS reminders (non-mCCT districts) or mCCTs (mCCT districts)" | D=""In year 2 (October 1, 2022, till October 31, 2023) of the Program, 911,645 children enrolled in SEIR, out of which 65.3% (595,386/911,645) were eligible for incentives. " IRD, mCCTs for Immunization Annual Report 2023, p. 1. We estimate the % of eligible children in high coverage districts using data from IRD on the number of caregivers with infants with phone numbers."
    B:C  entered values: B=0.275, C=0.65  fmt 0%
[26] A="Total additional (non-incentive) costs in each group" | D="Calculation"
    B  =B3*B22   <- as written in B26  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2638699.824
    C  =C3*C22+C23   <- as written in C26  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=5791566.842
[27] A="Number eligible over the grant period in each group" | D="Calculation"
    B:C  =B24*B25   <- as written in B27  fmt #,##0
        values: B=934271.3446, C=785906.7696
[28] A="Total additional (non-incentive) costs per each eligible infant" | D="Calculation"
    B:C  =B26/B27   <- as written in B28  fmt "$"#,##0.00
        values: B=2.824339887, C=7.36927975
[29] A="Total (non-incentive) costs per each eligible infant, ZM" | D="Calculation"
    B:C  =B3*B22/B27   <- as written in B29  fmt "$"#,##0.00
        values: B=2.824339887, C=3.078558767
[30] A="Total (non-incentive) costs per each eligible infant, mCCTs" | D="Calculation"
    B  entered values: B=0  fmt "$"#,##0.00
    C  =C23/C27   <- as written in C30  fmt "$"#,##0.00
        values: C=4.290720983
[31] A="Total costs per eligible infant (current USD)" | D="Calculation"
    B:C  =B15+B28   <- as written in B31  fmt "$"#,##0.00
        values: B=2.824339887, C=11.16482418
[33] A="Room for more funding (all of Sindh, at scale)"
[34] A="Annual room for more funding by group" | D="Calculation"
    B:C  =B31*B27/2   <- as written in B34  fmt "$"#,##0
        values: B=1319349.912, C=4387255.454
[35] A="Annual room for more funding, non-incentives" | D="Calculation"
    B  =B31*B27/2   <- as written in B35  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1319349.912
    C  =C28*C27/2   <- as written in C35  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2895783.421
[36] A="Annual room for more funding, incentives" | D="Calculation"
    C  =C27*C15/2   <- as written in C36  fmt "$"#,##0
        values: C=1491472.032
[37] A="Annual room for more funding" | D="Calculation"
    B  =sum(B34:C34)   <- as written in B37  fmt "$"#,##0
        values: B=5706605.366
[38] A="Check: Alternative calculation"
    B  =B20/2+C27/2*C15   <- as written in B38  fmt "$"#,##0
        values: B=5706605.366
[39] A="Check: IRD budget for one year (average of year 5 and 6)" [note] | D="Non-incentives / Incentives"
    B  =AVERAGE(3767392,4004694)+B18/3   <- as written in B39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4215133.333
    C  =AVERAGE(3410828,3581369)   <- as written in C39  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3496098.5
[41] A="Costs to government and Gavi"
[42] A="Costs per routine immunization"
[43] A="Average coverage" | C="Calculation"
    B  =average('Vaccine efficacy and deaths amo'!D46:D51)   <- as written in B43  fmt 0%
        values: B=0.7244820222
[44] A="Routine immunization, Pakistan, spending 2019, $" | C="WHO, Immunization Financing Indicators, "Total expenditure (from all sources of financing) on routine immunization (US$)", Pakistan, 2019" | D="WHO, "Immunization expenditure indicators""
    B  entered values: B=145096721  fmt "$"#,##0
[45] A="U5 population, 2019" | C="WHO vaccine-preventable diseases: monitoring system. 2020 global summary, Pakistan" | D="Source: WHO immunization database" [note]
    B  entered values: B=27668000  fmt #,##0
[46] A="U1 population, 2019" [note] | C="Calculation"
    B  =B45/5   <- as written in B46  fmt #,##0
        values: B=5533600
[47] A="Immunised, number" | C="Calculation"
    B  =B46*B43   <- as written in B47  fmt #,##0
        values: B=4008993.718
[48] A="Cost per RI" | C="Calculation"
    B  =B44/B47   <- as written in B48  fmt "$"#,##0.00
        values: B=36.19280328
[50] A="Split of costs between government and Gavi"
[51] A="Of RI vaccinations costs in Pakistan, what % is paid by the government" | C="See note" [note]
    B  entered values: B=0.45  fmt 0%
[52] A="% Gavi spending" | C="Calculation"
    B  =1-B51   <- as written in B52  fmt 0%
        values: B=0.55
[53] A="Government cost for additional full immunization" | C="Calculation"
    B  =$B$48*B51   <- as written in B53  fmt "$"#,##0.00
        values: B=16.28676148
[54] A="Gavi cost per additional full immunization" | C="Calculation"
    B  =$B$48*B52   <- as written in B54  fmt "$"#,##0.00
        values: B=19.90604181
```
