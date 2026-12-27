# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A:D  ='CEA Main'!A1   <- as written in A1
        values: A=Group:, B=High coverage districts, C=Low coverage districts, D=Notes
[2] D="Set in "CEA Main" tab. Do not adjust values in this spreadsheet."
    A:C  ='CEA Main'!A6   <- as written in A2
        values: A=Incentive amount per visit (current USD), B=0, C=1.26
[3] A="Percent of cohort in each group" | D="Set in "CEA Main" tab. Do not adjust values in this spreadsheet."
    B:C  ='CEA Main'!B5   <- as written in B3  fmt 0%
        values: B=0.676784457, C=0.323215543
[5] A="Incentive costs"
[6] A="Transaction charges" | D="IRD budget shared September 28 shows 10% cost of transaction and 3% withholding tax, in addition to 5% indirect cost (included below). See this spreadsheet: https://docs.google.com/spreadsheets/d/19cm2HCjOKvFUiYxnOEJznuKSBQ4JbuTLzFSySERC90g/edit#gid=1831308725&range=B22:K32"
    B:C  =10%+3%   <- as written in B6  fmt 0%
        values: B=0.13, C=0.13
[7] A="Charges per transaction" | D="Calculation"
    B:C  =B6*B2   <- as written in B7  fmt "$"#,##0.00
        values: B=0, C=0.1638
[8] A="Indirect costs on incentives" | D="IRD budget shared September 22 shows 5% indirect cost. See this spreadsheet: https://docs.google.com/spreadsheets/d/19cm2HCjOKvFUiYxnOEJznuKSBQ4JbuTLzFSySERC90g/edit#gid=1831308725&range=B22:K32"
    B  entered values: B=0.05  fmt 0%
    C  =$B8   <- as written in C8  fmt 0%
        values: C=0.05
[9] A="Encashment rate, i.e., percent who redeem incentive" | D="Encashment rate for mobile top-ups is assumed to be 100%."
    B  entered values: B=1  fmt 0%
    C  =$B9   <- as written in C9  fmt 0%
        values: C=1
[10] A="Percent of transfers "wasted" due to fraud" | D="This is a rough guess and is similar to the adjustment we use for New Incentives (see here)."
    B  entered values: B=0.1  fmt 0%
    C  =$B10   <- as written in C10  fmt 0%
        values: C=0.1
[11] A="Total incentive cost per visit" | D="Calculation."
    B:C  =(B2+B7)*(1+B10)*B9*(1+B8)   <- as written in B11  fmt "$"#,##0.00
        values: B=0, C=1.644489
[12] A="Number of visits possible" | D="Birth, 6 weeks, 10 weeks, 14 weeks, 9 months, 15 months"
    B  entered values: B=6  fmt #,##0
    C  =$B$12   <- as written in C12  fmt #,##0
        values: C=6
[13] A="Percent of visits completed by those eligible for program" | D="Calculation. This is unweighted vaccination rate across sequence."
    B:C  entered values: B=0.6648737, C=0.5525022664  fmt 0%
[14] A="Average number of visits completed" | D="Calculation"
    B:C  =B12*B13   <- as written in B14  fmt #,##0.00
        values: B=3.9892422, C=3.315013599
[15] A="Total incentive costs for each eligible infant" | D="Calculation"
    B:C  =B11*B14   <- as written in B15  fmt "$"#,##0.00
        values: B=0, C=5.451503398
[17] A="Additional (non-incentive) costs"
[18] A="Annual costs to run ZM with mCCTs in Sindh" | D="Based on budget provided by IRD on September 28. This is intended to capture costs once the program is at scale, so we use Year 3 costs, i.e., once the program has been rolled out Sindh-wide. See this spreadsheet: https://docs.google.com/spreadsheets/d/19cm2HCjOKvFUiYxnOEJznuKSBQ4JbuTLzFSySERC90g/edit#gid=1831308725&range=J20"
    B  entered values: B=3200542  fmt "$"#,##0
    C  =$B18   <- as written in C18  fmt "$"#,##0
        values: C=3200542
[19] A="Additional costs (phones and laptops)" | D="Based on budged provided by IRD on September 28. Divide cost by 3 (assuming laptops and phones last 3 years). See this spreadsheet: https://docs.google.com/spreadsheets/d/19cm2HCjOKvFUiYxnOEJznuKSBQ4JbuTLzFSySERC90g/edit#gid=1831308725&range=H38" [note]
    B  =819677/3   <- as written in B19  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=273225.6667
    C  =$B$19   <- as written in C19  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=273225.6667
[20] A="Total annual costs to run ZM with mCCTs in Sindh" | D="Calculation"
    B:C  =B18+B19   <- as written in B20  fmt "$"#,##0
        values: B=3473767.667, C=3473767.667
[21] A="Percent of non-incentive costs due to ZM" | D="This is a rough guess." [note]
    B  entered values: B=0.6  fmt 0%
    C  =B21   <- as written in C21  fmt 0%
        values: C=0.6
[22] A="Total annual (non-incentive) costs to run ZM in Sindh" | D="Calculation"
    B:C  =B21*B20   <- as written in B22  fmt "$"#,##0
        values: B=2084260.6, C=2084260.6
[23] A="Total annual (non-incentive) costs to run mCCTs in Sindh" | D="Calculation"
    B:C  =(1-B21)*B20   <- as written in B23  fmt "$"#,##0
        values: B=1389507.067, C=1389507.067
[24] A="Surviving infants in Sindh" | D="1,715,475 is surviving infants estimate from 2021. We allow for 2% population growth from 2021 to middle of implementation period (assuming middle of implementation period is 2022). 2% population growth is from here: https://datacommons.org/place/country/PAK?utm_medium=explore&mprop=count&popt=Person&hl=en. We use surviving infants, rather than live birth cohort (which is larger), to be conservati…" [note]
    B  =1715475*(1.02)   <- as written in B24  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1749784.5
    C  =$B$24   <- as written in C24  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1749784.5
[25] A="Percent of birth cohort that is eligible for mCCTs" | D="Some caregivers may be ineligible to receive mCCTs or other services, such as SMS reminders, because they do not have a cell phone. In the Korangi trial, IRD reported 7.5% of households were ineligible to receive incentives due to lack of a cell phone and estimated that Korangi is representative of Sindh in terms of coverage. We estimate coverage is lower in low-coverage areas, though we are uncer…" [note]
    B:C  entered values: B=0.95, C=0.9  fmt 0%
[26] A="Total additional (non-incentive) costs in each group" | D="Calculation"
    B  =B3*B22   <- as written in B26  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1410595.178
    C  =C3*C22+C23   <- as written in C26  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2063172.488
[27] A="Number eligible annually in each group" | D="Calculation"
    B:C  =B24*B25*B3   <- as written in B27  fmt #,##0
        values: B=1125015.605, C=509001.7926
[28] A="Total additional (non-incentive) costs per each eligible infant" | D="Calculation"
    B:C  =B26/B27   <- as written in B28  fmt "$"#,##0.00
        values: B=1.253844989, C=4.053369788
[29] A="Total (non-incentive) costs per each eligible infant, ZM" | D="Calculation"
    B:C  =B3*B22/B27   <- as written in B29  fmt "$"#,##0.00
        values: B=1.253844989, C=1.323503043
[30] A="Total (non-incentive) costs per each eligible infant, mCCTs" | D="Calculation"
    B  entered values: B=0  fmt "$"#,##0.00
    C  =C23/C27   <- as written in C30  fmt "$"#,##0.00
        values: C=2.729866745
[31] A="Total costs per eligible infant (current USD)" | D="Calculation"
    B:C  =B15+B28   <- as written in B31  fmt "$"#,##0.00
        values: B=1.253844989, C=9.504873186
[33] A="Room for more funding (all of Sindh, at scale)"
[34] A="Annual room for more funding by group" | D="Calculation"
    B:C  =B31*B27   <- as written in B34  fmt "$"#,##0
        values: B=1410595.178, C=4837997.49
[35] A="Annual room for more funding" | D="Calculation"
    B  =sum(B34:C34)   <- as written in B35  fmt "$"#,##0
        values: B=6248592.668
[36] A="Check: Alternative calculation"
    B  =B20+C27*C15   <- as written in B36  fmt "$"#,##0
        values: B=6248592.668
[37] A="Check: IRD budget for year 3" [note]
    B  entered values: B=5807063  fmt "$"#,##0
[39] A="Costs to government and Gavi"
[40] A="Costs per routine immunization"
[41] A="Average coverage" | C="Calc"
    B  =average('Vaccine efficacy and deaths amo'!D46:D51)   <- as written in B41  fmt 0%
        values: B=0.7244820222
[42] A="RI, Pakistan, spending 2019, $" | C="WHO, Immunization Financing Indicators, "Total expenditure (from all sources of financing) on routine immunization (US$)", Pakistan, 2019" | D="https://www.who.int/teams/immunization-vaccines-and-biologicals/vaccine-access/planning-and-financing/immunization-financing-indicators"
    B  entered values: B=145096721  fmt "$"#,##0
[43] A="U5, 2019" | C="WHO vaccine-preventable diseases: monitoring system. 2020 global summary, Pakistan" | D="https://apps.who.int/immunization_monitoring/globalsummary/countries?countrycriteria%5Bcountry%5D%5B%5D=PAK"
    B  entered values: B=27668000  fmt #,##0
[44] A="U1, 2019" | C="Calc"
    B  =B43/5   <- as written in B44  fmt #,##0
        values: B=5533600
[45] A="Immunised, number" | C="Calc"
    B  =B44*B41   <- as written in B45  fmt #,##0
        values: B=4008993.718
[46] A="Cost per RI" | C="Calc"
    B  =B42/B45   <- as written in B46  fmt "$"#,##0.00
        values: B=36.19280328
[48] A="Split of costs between government and Gavi"
[49] A="Of RI vaccinations costs in Pakistan, what % is paid by the government" | C="See note" [note]
    B  entered values: B=0.45  fmt 0%
[50] A="% Gavi spending" | C="Calc"
    B  =1-B49   <- as written in B50  fmt 0%
        values: B=0.55
[51] A="Government cost for additional full immunization" | C="Calc"
    B  =$B$46*B49   <- as written in B51  fmt "$"#,##0.00
        values: B=16.28676148
[52] A="Gavi cost per additional full immunization" | C="Calc"
    B  =$B$46*B50   <- as written in B52  fmt "$"#,##0.00
        values: B=19.90604181
```
