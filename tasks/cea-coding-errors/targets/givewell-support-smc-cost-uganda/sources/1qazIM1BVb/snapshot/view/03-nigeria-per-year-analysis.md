# Nigeria per-year analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-year analysis, Nigeria"
[2] H="Overall (2018-2023)" | I="Notes"
    B:G  entered values: B=2018, C=2019, D=2020, E=2021, F=2022, G=2023
[3] A="Costs"
[4] A="Costs covered by governments" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!C84   <- as written in B4  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=936784.4584
    C  ='Source 2019 costs'!E60   <- as written in C4  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=1369268.533
    D  ='Source 2020 costs'!E63   <- as written in D4  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=1974872.068
    E  ='Source 2021 costs'!E92   <- as written in E4  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=3699112.2
    F  ='Source 2022 costs'!E86   <- as written in F4  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=5334291.878
    G  ='Source 2023 costs'!E97   <- as written in G4  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=4425071.237
    H  =sum(B4:G4)   <- as written in H4  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=17739400.37
[5] A="Costs covered by Malaria Consortium" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!C82   <- as written in B5  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=7401985.151
    C  ='Source 2019 costs'!E58   <- as written in C5  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=11739409.79
    D  ='Source 2020 costs'!E61   <- as written in D5  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=17068385.36
    E  ='Source 2021 costs'!E90   <- as written in E5  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=30668228.58
    F  ='Source 2022 costs'!E84   <- as written in F5  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=44895784.83
    G  ='Source 2023 costs'!E95   <- as written in G5  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=37532751.01
    H  =sum(B5:G5)   <- as written in H5  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=149306544.7
[6] A="Costs covered by other philanthropic actors" | I="See "2018 costs", "2019 costs", "2020 costs","2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!C83   <- as written in B6  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=567094
    C  ='Source 2019 costs'!E59   <- as written in C6  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=1085893
    D  ='Source 2020 costs'!E62   <- as written in D6  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=261333
    E  ='Source 2021 costs'!E91   <- as written in E6  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=1070545
    F  ='Source 2022 costs'!E85   <- as written in F6  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=662909
    G  ='Source 2023 costs'!E96   <- as written in G6  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=627248
    H  =sum(B6:G6)   <- as written in H6  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=4275022
[7] A="Total costs" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B:G  =sum(B4:B6)   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=8905863.61, C=14194571.32, D=19304590.43, E=35437885.78, F=50892985.71, G=42585070.24
    H  =sum(B7:G7)   <- as written in H7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=171320967.1
[8] A="Fraction of costs covered by governments" | I="Calculation"
    B:G  =B4/B7   <- as written in B8  (pattern 1 of 2 in this row)  fmt #%
        values: B=0.1051873798, C=0.09646423987, D=0.1023006458, E=0.1043829822, F=0.1048138914, G=0.1039113288
    H  =$H$4/$H$7   <- as written in H8  (pattern 2 of 2 in this row)  fmt #%
        values: H=0.1035448298
[10] A="Outputs"
[11] A="Total target population" | I="Source sheet: "Coverage""
    B  ='Source Coverage, 2017-2022'!D111   <- as written in B11  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=2302493
    C  ='Source Coverage, 2017-2022'!D172   <- as written in C11  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=3872293
    D  ='Source Coverage, 2017-2022'!D226   <- as written in D11  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=4313457
    E  ='Source Coverage, 2017-2022'!D280+'Source Coverage, 2017-2022'!E280   <- as written in E11  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=8041804
    F  ='Source Coverage, 2017-2022'!E340+'Source Coverage, 2017-2022'!F340   <- as written in F11  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=10719880
    G  ='2023 Coverage Analysis'!F2+'2023 Coverage Analysis'!G2   <- as written in G11  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=11499413
    H  =sum($B$11:$G$11)   <- as written in H11  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=40749340
[12] A="Adjustment to get from coverage survey figures to actual coverage (surveys may overestimate coverage due to unreliability of SMC cards and recall; they may underestimate coverage because antimalarial drugs may have been given to some children who were 5 years old or older (which would have some effect though less than for <5 year olds) and some children who migrated or who were outside of the spec…" | I="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology. See sh…"
    B:G  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85  fmt 0%
[13] A="Overall adjustment for lack of adherence to antimalarial drugs regimen" | I="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    B:G  ='Calc Adherence adjustment'!$B$42   <- as written in B13  fmt 0.0%
        values: B=0.938700566, C=0.938700566, D=0.938700566, E=0.938700566, F=0.938700566, G=0.938700566
[15] A="Total person-months of coverage (with adjustments)" | I="Calculation"
    B  ='Source Coverage, 2017-2022'!D125*B12*B13   <- as written in B15  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=5129160.367
    C  ='Source Coverage, 2017-2022'!D186*C12*C13   <- as written in C15  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=7282387.748
    D  ='Source Coverage, 2017-2022'!D240*D12*D13   <- as written in D15  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=10961775.8
    E  =sum('Source Coverage, 2017-2022'!D295,'Source Coverage, 2017-2022'!E295)*E13*E12   <- as written in E15  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=23811040.46
    F  =sum('Source Coverage, 2017-2022'!F355+'Source Coverage, 2017-2022'!E355)*F12*F13   <- as written in F15  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=35829841.27
    G  =sum('2023 Coverage Analysis'!F17,'2023 Coverage Analysis'!G17)*G12*G13   <- as written in G15  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=39021198.32
    H  =sum(B15:G15)   <- as written in H15  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=122035404
[16] A="Cost per output"
[17] A="Cost per SMC cycle administered" | I="Calculation"
    B:H  =B7/B15   <- as written in B17  fmt "$"#,##0.00
        values: B=1.736319977, C=1.949164452, D=1.7610824, E=1.4882964, F=1.420407792, G=1.091331688, H=1.403862826
[18] A="Cost per: equivalent child treated with 4 cycles" | I="Calculation"
    B:H  =B17*4   <- as written in B18  fmt "$"#,##0.00
        values: B=6.945279907, C=7.796657807, D=7.0443296, E=5.953185599, F=5.681631166, G=4.365326753, H=5.615451305
[19] A="Cost per: equivalent child treated with 5 cycles" | I="Calculation. Assumes same cost per cycle as 4 cycles (this is a simplification)."
    B:H  =B17*5   <- as written in B19  fmt "$"#,##0.00
        values: B=8.681599883, C=9.745822259, D=8.805412, E=7.441481998, F=7.102038958, G=5.456658441, H=7.019314131
```
