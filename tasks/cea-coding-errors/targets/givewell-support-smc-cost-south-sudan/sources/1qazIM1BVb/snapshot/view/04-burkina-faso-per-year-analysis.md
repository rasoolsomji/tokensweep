# Burkina Faso per-year analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-year analysis, Burkina Faso"
[2] H="Overall (2018-2023)" | I="Notes"
    B:G  entered values: B=2018, C=2019, D=2020, E=2021, F=2022, G=2023
[3] A="Costs"
[4] A="Costs covered by governments" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!D84   <- as written in B4  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=541157.3035
    C  ='Source 2019 costs'!C60   <- as written in C4  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=674499.6585
    D  ='Source 2020 costs'!B63   <- as written in D4  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=879577.734
    E  ='Source 2021 costs'!B92   <- as written in E4  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=1194682.952
    F  ='Source 2022 costs'!B86   <- as written in F4  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=1065362.319
    G  ='Source 2023 costs'!B97   <- as written in G4  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=1171984.186
    H  =sum(B4:G4)   <- as written in H4  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=5527264.154
[5] A="Costs covered by Malaria Consortium" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!D82   <- as written in B5  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=4275944.47
    C  ='Source 2019 costs'!C58   <- as written in C5  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=5782815.937
    D  ='Source 2020 costs'!B61   <- as written in D5  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=7601997.094
    E  ='Source 2021 costs'!B90   <- as written in E5  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=9904757.649
    F  ='Source 2022 costs'!B84   <- as written in F5  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=8966565.486
    G  ='Source 2023 costs'!B95   <- as written in G5  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=9940583.62
    H  =sum(B5:G5)   <- as written in H5  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=46472664.26
[6] A="Costs covered by other philanthropic actors" | I="See "2018 costs", "2019 costs", "2020 costs","2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!D83   <- as written in B6  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=0
    C  ='Source 2019 costs'!C59   <- as written in C6  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=0
    D  ='Source 2020 costs'!B62   <- as written in D6  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=0
    E  ='Source 2021 costs'!B91   <- as written in E6  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=252529.6564
    F  ='Source 2022 costs'!B85   <- as written in F6  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=0
    G  ='Source 2023 costs'!B96   <- as written in G6  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=0
    H  =sum(B6:G6)   <- as written in H6  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=252529.6564
[7] A="Total costs" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B:G  =sum(B4:B6)   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4817101.774, C=6457315.595, D=8481574.828, E=11351970.26, F=10031927.81, G=11112567.81
    H  =sum(B7:G7)   <- as written in H7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=52252458.07
[8] A="Fraction of costs covered by governments" | I="Calculation"
    B:G  =B4/B7   <- as written in B8  (pattern 1 of 2 in this row)  fmt #%
        values: B=0.1123408491, C=0.1044551174, D=0.1037045303, E=0.1052401411, F=0.1061971677, G=0.1054647501
    H  =$H$4/$H$7   <- as written in H8  (pattern 2 of 2 in this row)  fmt #%
        values: H=0.1057799835
[10] A="Outputs"
[11] A="Total target population" | I="Source sheet: "Coverage""
    B  ='Source Coverage, 2017-2022'!B111   <- as written in B11  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=892245
    C  ='Source Coverage, 2017-2022'!B172   <- as written in C11  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=1323841
    D  ='Source Coverage, 2017-2022'!B226   <- as written in D11  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1624300
    E  ='Source Coverage, 2017-2022'!B280   <- as written in E11  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2021753
    F  ='Source Coverage, 2017-2022'!B340+'Source Coverage, 2017-2022'!C340   <- as written in F11  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=2107982
    G  ='2023 Coverage Analysis'!B2+'2023 Coverage Analysis'!C2   <- as written in G11  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=2183049
    H  =sum($B$11:$G$11)   <- as written in H11  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=10153170
[12] A="Adjustment to get from coverage survey figures to actual coverage (surveys may overestimate coverage due to unreliability of SMC cards and recall; they may underestimate coverage because antimalarial drugs may have been given to some children who were 5 years old or older (which would have some effect though less than for <5 year olds) and some children who migrated or who were outside of the spec…" | I="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology. See sh…"
    B:G  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85  fmt 0%
[13] A="Overall adjustment for lack of adherence to antimalarial drugs regimen" | I="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    B:G  ='Calc Adherence adjustment'!$B$42   <- as written in B13  fmt 0.0%
        values: B=0.938700566, C=0.938700566, D=0.938700566, E=0.938700566, F=0.938700566, G=0.938700566
[15] A="Total person-months of coverage (with adjustments)" | I="Calculation"
    B  ='Source Coverage, 2017-2022'!B125*B12*B13   <- as written in B15  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=2530659.087
    C  ='Source Coverage, 2017-2022'!B186*C12*C13   <- as written in C15  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=3784675.431
    D  ='Source Coverage, 2017-2022'!B240*D12*D13   <- as written in D15  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=5009123.6
    E  ='Calc Burkina Faso 2021 coverage'!B28*E13*E12   <- as written in E15  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=6458843.468
    F  =sum('Source Coverage, 2017-2022'!B355+'Source Coverage, 2017-2022'!C355)*F12*F13   <- as written in F15  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=6536868.041
    G  =sum('2023 Coverage Analysis'!B17+'2023 Coverage Analysis'!C17)*G12*G13   <- as written in G15  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=6745119.786
    H  =sum(B15:G15)   <- as written in H15  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=31065289.41
[16] A="Cost per output"
[17] A="Cost per SMC cycle administered" | I="Calculation"
    B:H  =B7/B15   <- as written in B17  fmt "$"#,##0.00
        values: B=1.903496918, C=1.706174205, D=1.693225304, E=1.757585598, F=1.534668857, G=1.647497474, H=1.682020643
[18] A="Cost per: equivalent child treated with 4 cycles" | I="Calculation"
    B:H  =B17*4   <- as written in B18  fmt "$"#,##0.00
        values: B=7.613987673, C=6.824696821, D=6.772901214, E=7.030342391, F=6.138675429, G=6.589989895, H=6.728082571
[19] A="Cost per: equivalent child treated with 5 cycles" | I="Calculation. Assumes same cost per cycle as 4 cycles (this is a simplification)."
    B:H  =B17*5   <- as written in B19  fmt "$"#,##0.00
        values: B=9.517484592, C=8.530871026, D=8.466126518, E=8.787927989, F=7.673344286, G=8.237487368, H=8.410103214
```
