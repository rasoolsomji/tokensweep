# RUTF gap BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Concern RUTF gap" | C="Notes" | D="Sources"
[2] A="Inputs"
[3] A="RUTF carton gap in Concern's program, August 2026 to February 2027" | C="3,000 for GW facilities and 7,000 for non-GW facilities" | D="Katie Waller, Concern Worldwide US, email to GiveWell, March 25, 2026 (unpublished)"
    B  =3727+6518   <- as written in B3  fmt #,##0
        values: B=10245
[4] A="Dollars per carton Concern plans to procure" | C="I think this from a factory in Ethiopia based on what they said previous" | D="Katie Waller, Concern Worldwide US, email to GiveWell, March 25, 2026 (unpublished)"
    B  entered values: B=52  fmt "$"#,##0
[5] A="Share of RUTF that will be diverted" | C="From Nigeria model" | D="ACF local RUTF Procurement Nigeria Jul 2025 (live)"
    B  entered values: B=0.2  fmt 0%
[6] A="Cartons used per case treated, standard dose" | C="From Q1 report where they used a standard dose" | D="https://givewell.app.box.com/file/2128732474819"
    B  entered values: B=0.8  fmt 0.00
[7] A="Cartons used per case treated, reduced dose" | C="From Q2 report where they used a reduced dose. It was temporary but I think this accurately reflects reduced dose numbers because they used it to calculate the total RUTF gap assuming a reduced dose. However, it is a lot lower than PUI's reduced dose at 0.75 cartons per child." | D="https://files.givewell.org/files/Interventions/Concern_Worldwide/Concern_Worldwide_GW_Quarterly_Report_Aug-Dec_2025.pdf"
    B  entered values: B=0.56
[8] A="Chance that the gap is funded anyway" | C="This is a -25% funging adjustment"
    B  entered values: B=0.3  fmt 0%
[9] A="Units of value of other actors' spending in the counterfactual" | C="From CMAM funding sprint" | D="GiveWell, CMAM funding sprint implementer and CEA log (internal GiveWell spreadsheet, unpublished): data from our review of several hundred CMAM programs in the 2025 funding round. Not published, because it holds private program and cost data for a large number of implementers."
    B  entered values: B=0.01228
[10] A="Units of value per malnutrition case treated"
    B  ='Simple CEA'!B59*'Simple CEA'!B60*('Simple CEA'!B61-'Simple CEA'!B11)/'Simple CEA'!B5   <- as written in B10  fmt 0.0
        values: B=5.533887926
[11] A="Adjustment for red teaming updates" | C="Rough guess to account for caseload inflation, adjustment for incomplete coverage, medical costs averted. This is the same adjustment we made in the CMAM funding sprint, recorded at D9." | D="Similar to IRC's cost per case treated. GiveWell, malnutrition treatment CEA for IRC's year 6 standard protocol, 2025 (unpublished at the time of writing; still in vetting)."
    B  entered values: B=-0.2  fmt 0%
[13] A="Calculations"
[14] A="Cases per carton, standard dose"
    B  =1/B6   <- as written in B14  fmt #,##0.0
        values: B=1.25
[15] A="Cases per carton, reduced dose"
    B  =1/B7   <- as written in B15  fmt #,##0.0
        values: B=1.785714286
[16] A="Proportion of cases treated if the gap remains" | C="I assume Concern would switch to a reduced dose if they can't find funders for RUTF by April. This is a conservative assumption."
    B  =(B15/B14-1)   <- as written in B16  fmt 0%
        values: B=0.4285714286
[17] A="RUTF funding gap in Concern's program, August 2026 to February 2027"
    B  =B3*B4   <- as written in B17  fmt "$"#,##0
        values: B=532740
[18] A="Transport costs" | D="Concern Nutrition Supply Gap Budget.xlsx"
    B  entered values: B=100055.7  fmt "$"#,##0
[19] A="Additional cases treated if we fund"
    B  =(B3/B6*(1-B16))*(1-B5)   <- as written in B19  fmt 0
        values: B=5854.285714
[20] A="Units of value per malnutrition case treated, after adjustments"
    B  =B10*(1+B11)   <- as written in B20  fmt 0.0
        values: B=4.427110341
[21] A="Units of value from treating"
    B  =B19*B20   <- as written in B21  fmt 0
        values: B=25917.56882
[22] A="Units of value if we get funged"
    B  =B17*B9   <- as written in B22  fmt 0
        values: B=6542.0472
[23] A="Total units of value after funging adjustment"
    B  =B21*(1-B8)+B22*(B8)   <- as written in B23  fmt 0
        values: B=20104.91234
[24] A="Units of value per dollar in multiples of the benchmark"
    B  =B23/B17 /('Simple CEA'!B70/10000)   <- as written in B24  fmt #,##0.0
        values: B=11.33294142
[25] A="Units of value per dollar in multiples of the benchmark, including $100,056 in transport costs"
    B  =B23/sum(B17:B18) / ('Simple CEA'!B70 / 10000)   <- as written in B25  fmt #,##0.0
        values: B=9.541011755
[27] A="Therapeutic milk budget"
[28] A="F75 tins needed" | D="Katie Waller, Concern Worldwide US, email to GiveWell, March 25, 2026 (unpublished)"
    B  entered values: B=423
[29] A="F100 tins needed" | D="Katie Waller, Concern Worldwide US, email to GiveWell, March 25, 2026 (unpublished)"
    B  entered values: B=476  fmt #,##0
[30] A="F75 unit cost" | D="https://www.actionagainsthunger.org/story/what-is-therapeutic-milk/"
    B  entered values: B=3.45  fmt "$"#,##0.00
[31] A="F100 unit cost" | D="https://www.actionagainsthunger.org/story/what-is-therapeutic-milk/"
    B  entered values: B=3.89  fmt "$"#,##0.00
[32] A="Total cost"
    B  =B28*B30+B29*B31   <- as written in B32  fmt "$"#,##0
        values: B=3310.99
```
