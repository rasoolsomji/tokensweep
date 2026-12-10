# Mozambique analysis (including 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Mozambique, 2025/26-2026/27"
[3] A="Costs"
[4] E="Overall" | F="2025-26" | G="2026-27" | H="Total" | I="Notes"
[5] B="Total spending by Malaria Consortium (including research and overheads)" | I="See "Source: Summary 2025-27" sheet"
    F:H  ='Source Summary 2025-27'!B55   <- as written in F5  fmt "$"#,##0.00
        values: F=8634183.945, G=8822723.189, H=17456907.13
[6] B="Total spending by other philanthropic actors" | I="See "Source: Summary 2025-27" sheet"
    F:H  ='Source Summary 2025-27'!B60   <- as written in F6  fmt "$"#,##0.00
        values: F=0, G=0, H=0
[7] B="Total spending by governments" | I="See "Source: Summary 2025-27" sheet"
    F:H  ='Source Summary 2025-27'!B64   <- as written in F7  fmt "$"#,##0.00
        values: F=957281.7747, G=980188.1494, H=1937469.924
[8] B="Total spending" | I="Calculation"
    F:H  =sum(F5:F7)   <- as written in F8  fmt "$"#,##0.00
        values: F=9591465.72, G=9802911.339, H=19394377.06
[9] B="Total reported target population" | I="See "Coverage projection" sheet"
    F:G  ='Coverage projection'!B2   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=1613040, G=1667883.36
    H  =sum('Coverage projection'!B2:C2)   <- as written in H9  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=3280923.36
[10] B="Cost per child targeted covered by Malaria Consortium" | I="Calculation"
    F:H  =F5/F$9   <- as written in F10  fmt "$"#,##0.00
        values: F=5.352740133, G=5.289772295, H=5.320729934
[11] B="Cost per child targeted covered by other philanthropic actors" | I="Calculation"
    F:H  =F6/F$9   <- as written in F11  fmt "$"#,##0.00
        values: F=0, G=0, H=0
[12] B="Cost per child targeted covered by governments" | I="Calculation"
    F:H  =F7/F9   <- as written in F12  fmt "$"#,##0.00
        values: F=0.5934643745, G=0.587683871, H=0.5905258098
[13] B="Overall cost per child targeted" | I="Calculation"
    F:H  =sum(F10:F12)   <- as written in F13  fmt "$"#,##0.00
        values: F=5.946204508, G=5.877456166, H=5.911255744
[15] A="Coverage"
[17] B="Total person-months of coverage" | I="See "Coverage projection" sheet"
    F:G  ='Coverage projection'!B6   <- as written in F17  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=4812182.232, G=5309373.1
    H  =sum('Coverage projection'!B6:C6)   <- as written in H17  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=10121555.33
[18] B="Adjustment for dose adherence" | I="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    E  entered values: E=0.939  fmt 0%
[19] B="Adjustment for self-report bias" | I="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are somewhat overstated so, we apply a 15% discount. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consorti…" [note]
    E  entered values: E=0.85  fmt 0%
[20] B="Adjusted total person-months of coverage" | I="Calculation"
    F:H  =F17*$E$18*$E$19   <- as written in F20  fmt #,##0
        values: F=3840843.248, G=4237676.14, H=8078519.388
[22] A="Cost per output"
[24] B="Cost per SMC cycle administered (total costs / total person-months of coverage)" | I="Calculation"
    F:H  =F8/F20   <- as written in F24  fmt "$"#,##0.00
        values: F=2.49722915, G=2.313275252, H=2.400734111
[25] B="Fraction of costs covered by Malaria Consortium" | I="Calculation"
    F:H  =F5/F$8   <- as written in F25  fmt 0%
        values: F=0.9001944226, G=0.9000105055, H=0.9001014615
[26] B="Fraction of costs covered by other philanthropic actors" | I="Calculation"
    F:H  =F6/F$8   <- as written in F26  fmt 0%
        values: F=0, G=0, H=0
[27] B="Fraction of costs covered by governments" | I="Calculation"
    F:H  =F7/F$8   <- as written in F27  fmt 0%
        values: F=0.09980557744, G=0.09998949451, H=0.09989853855
[28] B="Number of SMC cycles per year" | I="Calculation"
    F:G  ='Coverage projection'!B5   <- as written in F28  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=4, G=4
    H  =average.weighted('Coverage projection'!B5,'Coverage projection'!B2*'Coverage projection'!B4,'Coverage projection'!C5,'Coverage projection'!C2*'Coverage projection'!C4)   <- Google-only formula recovered from the export wrapper, as in H28; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=4
```
