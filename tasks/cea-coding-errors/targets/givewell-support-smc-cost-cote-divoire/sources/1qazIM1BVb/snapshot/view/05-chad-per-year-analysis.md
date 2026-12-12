# Chad per-year analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-year analysis, Chad"
[2] H="Overall (2018-2023)" | I="Notes"
    B:G  entered values: B=2018, C=2019, D=2020, E=2021, F=2022, G=2023
[3] A="Costs"
[4] A="Costs covered by governments" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!E84   <- as written in B4  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=432828.8434
    C  ='Source 2019 costs'!D60   <- as written in C4  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=546696.548
    D  ='Source 2020 costs'!C63   <- as written in D4  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=695770.9586
    E  ='Source 2021 costs'!C92   <- as written in E4  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=657024.074
    F  ='Source 2022 costs'!C86   <- as written in F4  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=640783.7099
    G  ='Source 2023 costs'!C97   <- as written in G4  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=584466.5583
    H  =sum(B4:G4)   <- as written in H4  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=3557570.692
[5] A="Costs covered by Malaria Consortium" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!E82   <- as written in B5  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=3419989.137
    C  ='Source 2019 costs'!D58   <- as written in C5  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=4687097.274
    D  ='Source 2020 costs'!C61   <- as written in D5  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=6013395.52
    E  ='Source 2021 costs'!C90   <- as written in E5  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=5447189.323
    F  ='Source 2022 costs'!C84   <- as written in F5  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=5393122.128
    G  ='Source 2023 costs'!C95   <- as written in G5  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=4957352.465
    H  =sum(B5:G5)   <- as written in H5  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=29918145.85
[6] A="Costs covered by other philanthropic actors" | I="See "2018 costs", "2019 costs", "2020 costs","2021 costs," and "2022 costs" sheets."
    B  ='Source 2018 costs'!E83   <- as written in B6  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: B=0
    C  ='Source 2019 costs'!D59   <- as written in C6  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: C=0
    D  ='Source 2020 costs'!C62   <- as written in D6  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: D=0
    E  ='Source 2021 costs'!C91   <- as written in E6  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: E=0
    F  ='Source 2022 costs'!C85   <- as written in F6  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: F=0
    G  ='Source 2023 costs'!C96   <- as written in G6  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: G=0
    H  =sum(B6:G6)   <- as written in H6  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: H=0
[7] A="Total costs" | I="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B:G  =sum(B4:B6)   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3852817.981, C=5233793.822, D=6709166.479, E=6104213.397, F=6033905.838, G=5541819.024
    H  =sum(B7:G7)   <- as written in H7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=33475716.54
[8] A="Fraction of costs covered by governments" | I="Calculation"
    B:G  =B4/B7   <- as written in B8  (pattern 1 of 2 in this row)  fmt #%
        values: B=0.1123408491, C=0.1044551174, D=0.1037045303, E=0.1076345192, F=0.1061971677, G=0.1054647501
    H  =$H$4/$H$7   <- as written in H8  (pattern 2 of 2 in this row)  fmt #%
        values: H=0.1062731753
[10] A="Outputs"
[11] A="Total target population" | I="Source sheet: "Coverage""
    B  ='Source Coverage, 2017-2022'!C111   <- as written in B11  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=742015
    C  ='Source Coverage, 2017-2022'!C172   <- as written in C11  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=982616
    D  ='Source Coverage, 2017-2022'!C226   <- as written in D11  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=964894
    E  ='Source Coverage, 2017-2022'!C280   <- as written in E11  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1080566
    F  ='Source Coverage, 2017-2022'!D340   <- as written in F11  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1200706
    G  ='2023 Coverage Analysis'!D2   <- as written in G11  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1364199
    H  =sum($B$11:$G$11)   <- as written in H11  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=6334996
[12] A="Adjustment to get from coverage survey figures to actual coverage (surveys may overestimate coverage due to unreliability of SMC cards and recall; they may underestimate coverage because antimalarial drugs may have been given to some children who were 5 years old or older (which would have some effect though less than for <5 year olds) and some children who migrated or who were outside of the spec…" | I="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology. See sh…"
    B:G  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85  fmt 0%
[13] A="Overall adjustment for lack of adherence to antimalarial drugs regimen" | I="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    B:G  ='Calc Adherence adjustment'!$B$42   <- as written in B13  fmt 0.0%
        values: B=0.938700566, C=0.938700566, D=0.938700566, E=0.938700566, F=0.938700566, G=0.938700566
[15] A="Total person-months of coverage (with adjustments)" | I="Calculation"
    B  ='Source Coverage, 2017-2022'!C125*B12*B13   <- as written in B15  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=2097042.571
    C  ='Source Coverage, 2017-2022'!C186*C12*C13   <- as written in C15  (pattern 2 of 7 in this row)  fmt #,##0
        values: C=2288568.584
    D  ='Source Coverage, 2017-2022'!C240*D12*D13   <- as written in D15  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2857041.611
    E  ='Source Coverage, 2017-2022'!C295*E13*E12   <- as written in E15  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=3140054.929
    F  ='Source Coverage, 2017-2022'!D355*F12*F13   <- as written in F15  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=3409657.132
    G  ='2023 Coverage Analysis'!D17*G12*G13   <- as written in G15  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=4075299.886
    H  =sum(B15:G15)   <- as written in H15  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=17867664.71
[16] A="Cost per output"
[17] A="Cost per SMC cycle administered" | I="Calculation"
    B:H  =B7/B15   <- as written in B17  fmt "$"#,##0.00
        values: B=1.837262645, C=2.286928982, D=2.348291482, E=1.943982999, F=1.769651787, G=1.359855515, H=1.873536194
[18] A="Cost per: equivalent child treated with 4 cycles" | I="Calculation"
    B:H  =B17*4   <- as written in B18  fmt "$"#,##0.00
        values: B=7.349050579, C=9.147715927, D=9.393165929, E=7.775931995, F=7.078607149, G=5.439422058, H=7.494144776
[19] A="Cost per: equivalent child treated with 5 cycles" | I="Calculation. Assumes same cost per cycle as 4 cycles (this is a simplification)."
    B:H  =B17*5   <- as written in B19  fmt "$"#,##0.00
        values: B=9.186313224, C=11.43464491, D=11.74145741, E=9.719914994, F=8.848258937, G=6.799277573, H=9.367680969
```
