# Togo per-year analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-year analysis, Togo"
[2] E="Overall (2021-2023)" | F="Notes"
    B:D  entered values: B=2021, C=2022, D=2023
[3] A="Costs"
[4] A="Costs covered by governments" | F="See "2021 costs", "2022 costs", "2023 costs""
    B  ='Source 2021 costs'!F92   <- as written in B4  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=174088.4429
    C  ='Source 2022 costs'!G86   <- as written in C4  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=178607.3623
    D  ='Source 2023 costs'!G97   <- as written in D4  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=174940.0513
    E  =sum(B4:D4)   <- as written in E4  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=527635.8565
[5] A="Costs covered by Malaria Consortium" | F="See "2021 costs", "2022 costs", "2023 costs""
    B  ='Source 2021 costs'!F90   <- as written in B5  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=1443315.009
    C  ='Source 2022 costs'!G84   <- as written in C5  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=1503239.397
    D  ='Source 2023 costs'!G95   <- as written in D5  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=1483813.714
    E  =sum(B5:D5)   <- as written in E5  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=4430368.12
[6] A="Costs covered by other philanthropic actors" | F="See "2021 costs", "2022 costs", "2023 costs""
    B  ='Source 2021 costs'!F91   <- as written in B6  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=1457572.387
    C  ='Source 2022 costs'!G85   <- as written in C6  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=1300000
    D  ='Source 2023 costs'!G96   <- as written in D6  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=1300000
    E  =sum(B6:D6)   <- as written in E6  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=4057572.387
[7] A="Total costs" | F="Calculation"
    B:D  =sum(B4:B6)   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3074975.839, C=2981846.759, D=2958753.765
    E  =sum(B7:D7)   <- as written in E7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=9015576.363
[8] A="Fraction of costs covered by governments" | F="Calculation"
    B:D  =B4/B7   <- as written in B8  (pattern 1 of 2 in this row)  fmt #%
        values: B=0.05661457261, C=0.05989823646, D=0.05912626233
    E  =$E$4/$E$7   <- as written in E8  (pattern 2 of 2 in this row)  fmt #%
        values: E=0.05852491679
[10] A="Outputs"
[11] A="Total target population" | F="Source sheet: "Coverage""
    B  ='Source Coverage, 2017-2022'!F280   <- as written in B11  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=489389
    C  ='Source Coverage, 2017-2022'!G340   <- as written in C11  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=501696
    D  ='2023 Coverage Analysis'!I2   <- as written in D11  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=513148
    E  =sum($B$11:$D$11)   <- as written in E11  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=1504233
[12] A="Adjustment to get from coverage survey figures to actual coverage (surveys may overestimate coverage due to unreliability of SMC cards and recall; they may underestimate coverage because antimalarial drugs may have been given to some children who were 5 years old or older (which would have some effect though less than for <5 year olds) and some children who migrated or who were outside of the spec…" | F="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology. See sh…"
    B:D  entered values: B=0.85, C=0.85, D=0.85  fmt 0%
[13] A="Overall adjustment for lack of adherence to antimalarial drugs regimen" | F="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    B:D  ='Calc Adherence adjustment'!$B$42   <- as written in B13  fmt 0.0%
        values: B=0.938700566, C=0.938700566, D=0.938700566
[15] A="Total person-months of coverage (with adjustments)" | F="Calculation"
    B  ='Source Coverage, 2017-2022'!F295*B13*B12   <- as written in B15  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1364732.044
    C  ='Source Coverage, 2017-2022'!G355*C12*C13   <- as written in C15  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=1464300.978
    D  ='2023 Coverage Analysis'!I17*D12*D13   <- as written in D15  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1479710.632
    E  =sum(B15:D15)   <- as written in E15  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=4308743.654
[16] A="Cost per output"
[17] A="Cost per SMC cycle administered" | F="Calculation"
    B:E  =B7/B15   <- as written in B17  fmt "$"#,##0.00
        values: B=2.25317186, C=2.036361925, D=1.999548899, E=2.092390981
[18] A="Cost per: equivalent child treated with 4 cycles" | F="Calculation"
    B:E  =B17*4   <- as written in B18  fmt "$"#,##0.00
        values: B=9.012687441, C=8.1454477, D=7.998195597, E=8.369563925
[19] A="Cost per: equivalent child treated with 5 cycles" | F="Calculation. Assumes same cost per cycle as 4 cycles (this is a simplification)."
    B:E  =B17*5   <- as written in B19  fmt "$"#,##0.00
        values: B=11.2658593, C=10.18180963, D=9.997744496, E=10.46195491
```
