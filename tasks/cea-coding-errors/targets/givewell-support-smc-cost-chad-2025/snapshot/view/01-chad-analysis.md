# Chad analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Chad, 2025-2026"
[3] A="Costs"
[4] E="Overall" | H="Total" | I="Notes"
    F:G  entered values: F=2025, G=2026
[5] B="Total spending by Malaria Consortium (including research and overheads)" | I="See "Source: Summary 2025-26" sheet"
    F:H  ='Source Summary 2025-26'!B51   <- as written in F5  fmt "$"#,##0.00
        values: F=1680188.673, G=1678964.294, H=3359152.967
[6] B="Total spending by other philanthropic actors" | I="See "Source: Summary 2025-26" sheet"
    F:H  ='Source Summary 2025-26'!B57   <- as written in F6  fmt "$"#,##0.00
        values: F=0, G=0, H=0
[7] B="Total spending by governments" | I="See "Source: Summary 2025-26" sheet"
    F:H  ='Source Summary 2025-26'!B61   <- as written in F7  fmt "$"#,##0.00
        values: F=180457.6917, G=181901.437, H=362359.1287
[8] B="Total spending" | I="Calculation"
    F:H  =sum(F5:F7)   <- as written in F8  fmt "$"#,##0.00
        values: F=1860646.365, G=1860865.731, H=3721512.096
[9] B="Total reported target population" | I="See "Coverage projection" sheet"
    F:G  ='Coverage projection'!B2   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=276546.732, G=286502.4144
    H  =sum('Coverage projection'!B2:C2)   <- as written in H9  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=563049.1464
[10] B="Cost per child targeted covered by Malaria Consortium" | I="Calculation"
    F:H  =F5/F$9   <- as written in F10  fmt "$"#,##0.00
        values: F=6.075604874, G=5.860209932, H=5.966003126
[11] B="Cost per child targeted covered by other philanthropic actors" | I="Calculation"
    F:H  =F6/F$9   <- as written in F11  fmt "$"#,##0.00
        values: F=0, G=0, H=0
[12] B="Cost per child targeted covered by governments" | I="Calculation"
    F:H  =F7/F9   <- as written in F12  fmt "$"#,##0.00
        values: F=0.6525395922, G=0.6349036793, H=0.643565719
[13] B="Overall cost per child targeted" | I="Calculation"
    F:H  =sum(F10:F12)   <- as written in F13  fmt "$"#,##0.00
        values: F=6.728144466, G=6.495113612, H=6.609568845
[15] A="Coverage"
[17] B="Total person-months of coverage" | I="See "Coverage projection" sheet"
    F:G  ='Coverage projection'!B6   <- as written in F17  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=1042028.086, G=1079541.097
    H  =sum('Coverage projection'!B6:C6)   <- as written in H17  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=2121569.183
[18] B="Adjustment for dose adherence" | I="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    E  entered values: E=0.939  fmt 0%
[19] B="Adjustment for self-report bias" | I="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology." [note]
    E  entered values: E=0.85  fmt 0%
[20] B="Adjusted total person-months of coverage" | I="Calculation"
    F:H  =F17*$E$18*$E$19   <- as written in F20  fmt #,##0
        values: F=831694.717, G=861635.7268, H=1693330.444
[22] A="Cost per output"
[24] B="Cost per SMC cycle administered (total costs / total person-months of coverage)" | I="Calculation"
    F:H  =F8/F20   <- as written in F24  fmt "$"#,##0.00
        values: F=2.237174683, G=2.159689615, H=2.197747114
[25] B="Fraction of costs covered by Malaria Consortium" | I="Calculation"
    F:H  =F5/F$8   <- as written in F25  fmt 0%
        values: F=0.9030134392, G=0.9022490264, H=0.9026312103
[26] B="Fraction of costs covered by other philanthropic actors" | I="Calculation"
    F:H  =F6/F$8   <- as written in F26  fmt 0%
        values: F=0, G=0, H=0
[27] B="Fraction of costs covered by governments" | I="Calculation"
    F:H  =F7/F$8   <- as written in F27  fmt 0%
        values: F=0.09698656078, G=0.09775097361, H=0.09736878973
[28] B="Number of SMC cycles per year" | I="Calculation"
    F:G  ='Coverage projection'!B5   <- as written in F28  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=4, G=4
    H  =average.weighted('Coverage projection'!B5,'Coverage projection'!B2*'Coverage projection'!B4,'Coverage projection'!C5,'Coverage projection'!C2*'Coverage projection'!C4)   <- Google-only formula recovered from the export wrapper, as in H28; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=4
```
