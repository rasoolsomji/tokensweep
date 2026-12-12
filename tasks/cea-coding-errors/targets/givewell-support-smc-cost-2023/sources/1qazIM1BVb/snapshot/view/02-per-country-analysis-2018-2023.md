# Per-country analysis (2018-2023

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-country analysis, selected countries, 2018-2023"
[2] A="This includes costs and target populations only from more recent years of Malaria Consortium's operations, 2018-2023, which may be more indicative of future cost-per-cycles."
[3] A="Costs"
[4] B="Burkina Faso (2018-2023)" | C="Chad (2018-2023)" | D="Nigeria (2018-2023)" | E="Togo (2021-2023)" | F="Notes"
[5] A="Total spending by Malaria Consortium (including research and overheads)"
    B:C  ='Source 2018 costs'!D82+'Source 2019 costs'!C58+'Source 2020 costs'!B61+'Source 2021 costs'!B90+'Source 2022 costs'!B84+'Source 2023 costs'!B95   <- as written in B5  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=46472664.26, C=29918145.85
    D  ='Source 2018 costs'!C82+'Source 2019 costs'!E58+'Source 2020 costs'!E61+'Source 2021 costs'!E90+'Source 2022 costs'!E84+'Source 2023 costs'!E95   <- as written in D5  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=149306544.7
    E  ='Source 2022 costs'!G84+'Source 2021 costs'!F90+'Source 2023 costs'!G95   <- as written in E5  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=4430368.12
[6] A="Total spending by other philanthropic actors"
    B:C  =sum('Source 2018 costs'!D83,'Source 2019 costs'!C59,'Source 2020 costs'!B62,'Source 2021 costs'!B91,'Source 2022 costs'!B85,'Source 2023 costs'!B96)   <- as written in B6  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=252529.6564, C=0
    D  =sum('Source 2018 costs'!C83,'Source 2019 costs'!E59,'Source 2020 costs'!E62,'Source 2021 costs'!E91,'Source 2022 costs'!E85,'Source 2023 costs'!E96)   <- as written in D6  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=4275022
    E  ='Source 2022 costs'!G85+'Source 2021 costs'!F91+'Source 2023 costs'!G96   <- as written in E6  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=4057572.387
[7] A="Total spending by governments"
    B:C  ='Source 2018 costs'!D84+'Source 2019 costs'!C60+'Source 2020 costs'!B63+'Source 2021 costs'!B92+'Source 2022 costs'!B86+'Source 2023 costs'!B97   <- as written in B7  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=5527264.154, C=3557570.692
    D  ='Source 2018 costs'!C84+'Source 2019 costs'!E60+'Source 2020 costs'!E63+'Source 2021 costs'!E92+'Source 2022 costs'!E86+'Source 2023 costs'!E97   <- as written in D7  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=17739400.37
    E  ='Source 2022 costs'!G86+'Source 2021 costs'!F92+'Source 2023 costs'!G97   <- as written in E7  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=527635.8565
[8] A="Total spending"
    B:D  =sum(B5:B7)   <- as written in B8  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=52252458.07, C=33475716.54, D=171320967.1
    E  =SUM(E5:E7)   <- as written in E8  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=9015576.363
[9] A="Total reported target population (2018-2022)"
    B  ='Source Coverage, 2017-2022'!B111+'Source Coverage, 2017-2022'!B172+'Source Coverage, 2017-2022'!B226+'Source Coverage, 2017-2022'!B280+'Source Coverage, 2017-2022'!B340+'Source Coverage, 2017-2022'!C340+'2023 Coverage Analysis'!B2+'2023 Coverage Analysis'!C2   <- as written in B9  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=10153170
    C  ='Source Coverage, 2017-2022'!C111+'Source Coverage, 2017-2022'!C172+'Source Coverage, 2017-2022'!C226+'Source Coverage, 2017-2022'!C280+'Source Coverage, 2017-2022'!D340+'2023 Coverage Analysis'!D2   <- as written in C9  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=6334996
    D  ='Source Coverage, 2017-2022'!D111+'Source Coverage, 2017-2022'!D172+'Source Coverage, 2017-2022'!D226+'Source Coverage, 2017-2022'!D280+'Source Coverage, 2017-2022'!E280+'Source Coverage, 2017-2022'!E340+'Source Coverage, 2017-2022'!F340+'2023 Coverage Analysis'!F2+'2023 Coverage Analysis'!G2   <- as written in D9  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=40749340
    E  ='Source Coverage, 2017-2022'!G340+'Source Coverage, 2017-2022'!F280+'2023 Coverage Analysis'!I2   <- as written in E9  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=1504233
[10] A="Cost per child targeted covered by Malaria Consortium"
    B:E  =B5/B$9   <- as written in B10  fmt "$"#,##0.00
        values: B=4.577158095, C=4.722677938, D=3.664023631, E=2.945267203
[11] A="Cost per child targeted covered by other philanthropic actors"
    B:E  =B6/B$9   <- as written in B11  fmt "$"#,##0.00
        values: B=0.0248720012, C=0, D=0.1049102145, E=2.697436093
[12] A="Cost per child targeted covered by governments"
    B:D  =B7/B9   <- as written in B12  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.544388024, C=0.5615742602, D=0.4353297593
    E  =E7/E$9   <- as written in E12  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=0.3507673721
[13] A="Overall cost per child targeted"
    B:D  =sum(B10:B12)   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=5.14641812, C=5.284252198, D=4.204263605
    E  =E8/E$9   <- as written in E13  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=5.993470668
[15] A="Adjustments"
[16] A="Adjustment for self-report bias" | F="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology."
    B  entered values: B=0.85  fmt 0%
[17] A="Adjustment for adherence to second and third doses" | F="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    B  ='Calc Adherence adjustment'!B42   <- as written in B17  fmt 0%
        values: B=0.938700566
[19] A="Outputs"
[20] A="Total person-months of coverage (2018-2023) (with adjustments)" [note]
    B  =('Source Coverage, 2017-2022'!B125+'Source Coverage, 2017-2022'!B186+'Source Coverage, 2017-2022'!B240+'Calc Burkina Faso 2021 coverage'!B28+'Source Coverage, 2017-2022'!B355+'Source Coverage, 2017-2022'!C355+'2023 Coverage Analysis'!B17+'2023 Coverage Analysis'!C17)*$B$16*$B$17   <- as written in B20  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=31065289.41
    C  =('Source Coverage, 2017-2022'!C125+'Source Coverage, 2017-2022'!C186+'Source Coverage, 2017-2022'!C240+'Source Coverage, 2017-2022'!C295+'Source Coverage, 2017-2022'!D355+'2023 Coverage Analysis'!D17)*$B$16*$B$17   <- as written in C20  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=17867664.71
    D  =sum('Source Coverage, 2017-2022'!D125,'Source Coverage, 2017-2022'!D186,'Source Coverage, 2017-2022'!D240,'Source Coverage, 2017-2022'!D295,'Source Coverage, 2017-2022'!E295+'Source Coverage, 2017-2022'!E355+'Source Coverage, 2017-2022'!F355+'2023 Coverage Analysis'!F17+'2023 Coverage Analysis'!G17)*$B$16*$B$17   <- as written in D20  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=122035404
    E  =Sum('Source Coverage, 2017-2022'!G355,'Source Coverage, 2017-2022'!F295+'2023 Coverage Analysis'!I17)*$B$16*$B$17   <- as written in E20  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=4308743.654
[22] A="Cost per output"
[23] A="Cost per SMC cycle administered (total costs / total person-months of coverage)" | F="Calculation"
    B:E  =B8/B20   <- as written in B23  fmt "$"#,##0.00
        values: B=1.682020643, C=1.873536194, D=1.403862826, E=2.092390981
[24] A="Cost per: equivalent child treated with 4 cycles" | F="Calculation. Assumes cost per cycle is the same regardless of whether a child receives 4 or 5 cycles. This is a simplification."
    B:E  =B23*4   <- as written in B24  fmt "$"#,##0.00
        values: B=6.728082571, C=7.494144776, D=5.615451305, E=8.369563925
[25] A="Cost per: equivalent child treated with 5 cycles" | F="Calculation. Assumes cost per cycle is the same regardless of whether a child receives 4 or 5 cycles. This is a simplification."
    B:E  =B23*5   <- as written in B25  fmt "$"#,##0.00
        values: B=8.410103214, C=9.367680969, D=7.019314131, E=10.46195491
[28] A="Additional notes"
[29] A="- Our calculations above rely on post-round survey results, rather than post-cycle survey results. See here for a discussion of the methodology of post-round and post-cycle surveys and why we rely on post-round results."
[30] A="-There was no nationally representative post-round survey for Burkina Faso for 2021, so we rely on past results to estimate coverage. (See tab "Calc: Burkina Faso 2021 coverage")"
```
