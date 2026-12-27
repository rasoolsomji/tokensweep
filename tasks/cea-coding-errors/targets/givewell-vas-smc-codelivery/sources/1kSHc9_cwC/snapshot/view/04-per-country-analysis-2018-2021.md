# Per-country analysis (2018-2021

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-country analysis, selected countries, 2018-2021"
[2] A="This includes costs and target populations only from more recent years of Malaria Consortium's operations, 2018-2021, which may be more indicative of future cost-per-cycles."
[3] A="Costs"
[4] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Notes"
[5] A="Total spending by Malaria Consortium (including research and overheads)" | E="See "2018 costs", "2019 costs","2020 costs", and "2021 costs" sheets."
    B:C  ='Source 2018 costs'!D82+'Source 2019 costs'!C58+'Source 2020 costs'!B61+'Source 2021 costs'!B88   <- as written in B5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=27565515.15, C=19567671.25
    D  ='Source 2018 costs'!C82+'Source 2019 costs'!E58+'Source 2020 costs'!E61+'Source 2021 costs'!E88   <- as written in D5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=66878008.88
[6] A="Total spending by other philanthropic actors" | E="See "2018 costs", "2019 costs", "2020 costs", and "2021 costs" sheets."
    B:C  =sum('Source 2018 costs'!D83,'Source 2019 costs'!C59,'Source 2020 costs'!B62,'Source 2021 costs'!B89)   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=252529.6564, C=0
    D  =sum('Source 2018 costs'!C83,'Source 2019 costs'!E59,'Source 2020 costs'!E62,'Source 2021 costs'!E89)   <- as written in D6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=2984865
[7] A="Total spending by governments" | E="See "2018 costs", "2019 costs","2020 costs", and "2021 costs" sheets."
    B:C  ='Source 2018 costs'!D84+'Source 2019 costs'!C60+'Source 2020 costs'!B63+'Source 2021 costs'!B90   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3251708.155, C=2311306.852
    D  ='Source 2018 costs'!C84+'Source 2019 costs'!E60+'Source 2020 costs'!E63+'Source 2021 costs'!E90   <- as written in D7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=7861728.715
[8] A="Total spending" | E="Calculation"
    B:D  =sum(B5:B7)   <- as written in B8  fmt "$"#,##0
        values: B=31069752.96, C=21878978.11, D=77724602.6
[9] A="Total target population (2018-2021)" | E="See "Coverage" sheet"
    B:C  ='Source Coverage'!B111+'Source Coverage'!B172+'Source Coverage'!B226+'Source Coverage'!B280   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5862139, C=3770091
    D  ='Source Coverage'!D111+'Source Coverage'!D172+'Source Coverage'!D226+'Source Coverage'!D280+'Source Coverage'!E280   <- as written in D9  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=18530047
[10] A="Cost per child targeted covered by Malaria Consortium" | E="Calculation"
    B:D  =B5/B$9   <- as written in B10  fmt "$"#,##0.00
        values: B=4.702296406, C=5.190238446, D=3.609165637
[11] A="Cost per child targeted covered by other philanthropic actors" | E="Calculation"
    B:D  =B6/B$9   <- as written in B11  fmt "$"#,##0.00
        values: B=0.04307807378, C=0, D=0.1610824301
[12] A="Cost per child targeted covered by governments" | E="Calculation"
    B:D  =B7/B9   <- as written in B12  fmt "$"#,##0.00
        values: B=0.5546965289, C=0.6130639424, D=0.4242692269
[13] A="Overall cost per child targeted" | E="Calculation"
    B:D  =sum(B10:B12)   <- as written in B13  fmt "$"#,##0.00
        values: B=5.300071008, C=5.803302389, D=4.194517294
[14] A="Outputs"
[16] A="Adjustment to get from coverage survey figures to actual coverage" | E="Arbitrary assumption, based on one's view of how reliable the coverage surveys are and one's prior about whether kids are likely to be reached with treatments. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology. See sheet "Coverage" for other comparisons."
    B:D  entered values: B=1, C=1, D=1  fmt 0%
[17] A="Adjustment for adherence to second and third doses" | E="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. It's possible that the first dose of SMC may not always be directly observed."
    B:D  ='Calc Adherence adjustment'!B29   <- as written in B17  fmt 0.0%
        values: B=0.9434190031, C=0.9288922016, D=0.9371016499
[18] A="Total person-months of coverage (2018-2021) (with adjustments)" [note] | E="See sheet "Coverage""
    B  =('Source Coverage'!B125+'Source Coverage'!B186+'Source Coverage'!B240+'Calc Burkina Faso 2021 coverage'!B28)*B17*B16   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=21026694.66
    C  =('Source Coverage'!C125+'Source Coverage'!C186+'Source Coverage'!C240+'Source Coverage'!C295)*C17*C16   <- as written in C18  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=12087317.75
    D  =sum('Source Coverage'!D125,'Source Coverage'!D186,'Source Coverage'!D240,'Source Coverage'!D295,'Source Coverage'!E295)*D17*D16   <- as written in D18  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=55416463.37
[19] A="Cost per output"
[20] A="Cost per SMC cycle administered (total costs / total person-months of coverage)" | E="Calculation"
    B:D  =B8/B18   <- as written in B20  fmt "$"#,##0.00
        values: B=1.477633716, C=1.810077187, D=1.402554365
[21] A="Cost per: equivalent child treated with 4 cycles" | E="Calculation. Assumes cost per cycle is the same regardless of whether a child receives 4 or 5 cycles. This is a simplification."
    B:D  =B20*4   <- as written in B21  fmt "$"#,##0.00
        values: B=5.910534863, C=7.240308748, D=5.610217461
[22] A="Cost per: equivalent child treated with 5 cycles" | E="Calculation. Assumes cost per cycle is the same regardless of whether a child receives 4 or 5 cycles. This is a simplification."
    B:D  =B20*5   <- as written in B22  fmt "$"#,##0.00
        values: B=7.388168578, C=9.050385935, D=7.012771826
[26] A="Additional notes"
[27] A="- Our calculations above rely on post-round survey results, rather than post-cycle survey results. See here for a discussion of the methodology of post-round and post-cycle surveys and why we rely on post-round results."
[28] A="-There was no nationally representative post-round survey for Burkina Faso for 2021, so we rely on past results to estimate coverage. (See tab "Calc: Burkina Faso 2021 coverage")"
```
