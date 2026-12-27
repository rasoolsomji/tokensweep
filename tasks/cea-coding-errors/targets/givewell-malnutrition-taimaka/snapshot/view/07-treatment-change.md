# Treatment change

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Nigeria, Gombe state" | C="Notes"
[2] A="Projected number of children treated by Taimaka"
[3] A="Number of moderate acute malnutrition (MAM) cases treated, 2023-2025"
    B  entered values: B=0
[4] A="Number of severe acute malnutrition (SAM) cases treated, 2023-2025"
    B  =B55   <- as written in B4  fmt #,##0
        values: B=53440
[5] A="Number of children treated as a percent of number of cases treated" [note]
    B  entered values: B=0.85  fmt 0%
[6] A="Number of MAM children treated, 2023-2025"
    B  =B3*B$5   <- as written in B6  fmt #,##0
        values: B=0
[7] A="Number of SAM children treated, 2023-2025"
    B  =B4*B$5   <- as written in B7  fmt #,##0
        values: B=45424
[9] A="Estimated counterfactual cases treated in the absence of Taimaka" [note]
[10] A="Percentage of MAM cases treated by Taimaka that would be treated without Taimaka"
    B  entered values: B=0  fmt 0%
[11] A="Percentage of SAM cases treated by Taimaka that would be treated without Taimaka"
    B  =B36/AVERAGE.WEIGHTED(B43,B38,B48,B45)   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0%
        values: B=0.0465520683
[13] A="Treatment change due to Taimaka program"
[14] A="Number of children with MAM who change from no treatment to Taimaka, 2023-2025"
    B  =B7*(1-B11)*0   <- as written in B14  fmt #,##0
        values: B=0
[15] A="Number of children with SAM who change from no treatment to Taimaka, 2023-2025"
    B  =B7*(1-B11)   <- as written in B15  fmt #,##0
        values: B=43309.41885
[16] A="Number of children with MAM who change from government treatment to Taimaka, 2023-2025"
    B  =B6*B10   <- as written in B16  fmt #,##0
        values: B=0
[17] A="Number of children with SAM who change from government treatment to Taimaka, 2023-2025"
    B  =B7*B11   <- as written in B17  fmt #,##0
        values: B=2114.58115
[19] A="Population in age range 1-59 months" [note]
[20] A="Funakaye"
    B  entered values: B=55120  fmt #,##0
[21] A="Yamaltu/Deba"
    B  entered values: B=98485  fmt #,##0
[22] A="Nafada"
    B  entered values: B=25124  fmt #,##0
[23] A="Akko"
    B  entered values: B=156409  fmt #,##0
[24] A="Billiri"
    B  entered values: B=35848  fmt #,##0
[25] A="Balanga"
    B  entered values: B=49986  fmt #,##0
[26] A="Shomgom"
    B  entered values: B=23271  fmt #,##0
[28] A="Total population 1-59 months in 7 LGAs in Gombe"
    B  =sum(B20:B26)   <- as written in B28  fmt #,##0
        values: B=444243
[29] A="Total population 6-59 months in 7 LGAs in Gombe" [note]
    B  =B28*53/59   <- as written in B29  fmt #,##0
        values: B=399065.7458
[31] A="Coverage of SAM cases"
[32] A="Caseload of children 1-59 months with severe acute malnutrition (SAM) treated by the state government" | C=""Currently, no other NGOs provide treatment in Gombe, and the state government treats only a few hundred cases a year. " Source: Taimaka, Project Proposal for GiveWell. We round upward to be conservative."
    B  entered values: B=1000
[33] A="Incident correction factor (ICF) for SAM" | C="See "Incidence correction factor" tab"
    B  ='Incidence correction factor (IC'!B4   <- as written in B33  fmt 0.0
        values: B=8
[34] A="Prevalence of SAM among children 6-59 months old" | C="See "Untreated mortality" tab"
    B  ='Untreated mortality'!G61   <- as written in B34  fmt 0.0%
        values: B=0.03542857143
[35] A="SAM coverage, government only, Taimaka best guess" | C="Calc. This is likely an overestimate because we are not accounting for the whole population (there are 11 LGAs in Gombe) and because we are assuming 1000 cases treated (vs the estimate of "a few hundred" by Taimaka). However, the final cost-effectiveness is not very sensitive to this input, so we have not spent much time refining it."
    B  =B32/(B29*B34*(1+B33))   <- as written in B35  fmt 0.00%
        values: B=0.007858857219
[36] A="SAM coverage, government only, GiveWell best guess" | C="We roughly multiply Taimaka's best guess by 2 to be conservative."
    B  =B35*2   <- as written in B36  fmt 0.00%
        values: B=0.01571771444
[38] A="Population 6-59 months in LGAs where Taimaka currently operates" [note]
    B  =sum(B20:B21)*53/59   <- as written in B38  fmt #,##0
        values: B=137984.1525
[39] A="SAM caseload in LGAs where Taimaka currently operates"
    B  =B38*(B33+1)*B34   <- as written in B39  fmt #,##0
        values: B=43997.23264
[40] A="SAM cases treated by Taimaka, 2025 estimate" | C=""Scenario 2, where we expand to 3 OTPs in each LGA in 2025, and add two more OTPs in a new LGA in 2026, then maintain that level in 2027, would cost roughly $1.3 million in 2025, then $1.7 million in 2026 and 2027, for a total of $4.7 million over 3 years. In this scenario, we would treat 15k patients in 2025, and 20k patients in 2026 and 2027, for a total of 55k patients." Taimaka, email to GiveW…"
    B  =15000   <- as written in B40  fmt #,##0
        values: B=15000
[41] A="SAM coverage among children 1-59 months old in current LGAs, Taimaka only"
    B  =B40/B39   <- as written in B41  fmt 0%
        values: B=0.3409305336
[42] A="% of cases covered by government in the counterfactual that will be covered by Taimaka instead (Taimaka best guess)" | C="Rough guess. Taimaka predicts some children would move from government to Taimaka treatment programs. "When a government CMAM Center is operating alongside several of our own OTPs, I would expect it to be the case that some of the patients being treated in the government facility would be able to travel to Taimaka's OTPs, while some would not be able to (and vice versa)... I unfortunately don't ha…"
    B  entered values: B=0.5  fmt 0%
[43] A="SAM coverage among children 6-59 months old in current LGAs, Taimaka and government"
    B  =B41+B36*B42   <- as written in B43  fmt 0.0%
        values: B=0.3487893908
[45] A="Population 6-59 months in potential expansion LGAs, 2023 projection" | C="We average the 6-59 month old population of the LGAs that Taimaka may choose for their program expansion, to get a rough estimate of future coverage in the average case."
    B  =AVERAGE(B22:B26)*53/59   <- as written in B45  fmt #,##0
        values: B=52216.31864
[46] A="SAM caseload in new LGA" | C=""Scenario 2, where we expand to 3 OTPs in each LGA in 2025, and add two more OTPs in a new LGA in 2026, then maintain that level in 2027, would cost roughly $1.3 million in 2025, then $1.7 million in 2026 and 2027, for a total of $4.7 million over 3 years. In this scenario, we would treat 15k patients in 2025, and 20k patients in 2026 and 2027, for a total of 55k patients." Taimaka, email to GiveW…"
    B  =20000-15000   <- as written in B46  fmt #,##0
        values: B=5000
[47] A="SAM coverage among children 1-59 months in new LGA, Taimaka only"
    B  =B46/(B45*B34*(B33+1))   <- as written in B47  fmt 0.00%
        values: B=0.3003084858
[48] A="SAM coverage among children 1-59 months in new LGA, Taimaka and government"
    B  =B47+B36*B42   <- as written in B48  fmt 0.00%
        values: B=0.308167343
[50] A="Total Patients" [note]
[51] A="2025, Total patients"
    B  entered values: B=14120
[52] A="2026, Total patients"
    B  entered values: B=19160
[53] A="2027, Total patients"
    B  entered values: B=20160
[55] A="Total, 2025-2027"
    B  =SUM(B51:B53)   <- as written in B55
        values: B=53440
```
