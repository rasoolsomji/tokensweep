# Chad analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Chad, 2025-2026"
[3] A="Costs"
[4] E="Overall" | H="Total" | I="Notes"
    F:G  entered values: F=2026, G=2027
[5] B="Total spending by Malaria Consortium (including research and overheads)" | I="See "Source: Summary 2025-26" sheet"
    F  ='Source Summary 2026-27'!B46   <- as written in F5  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: F=4375096.481
    G  ='Source Summary 2026-27'!D46   <- as written in G5  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: G=6051978.231
    H  ='Source Summary 2026-27'!F46   <- as written in H5  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: H=10427074.71
[6] B="Total spending by other philanthropic actors" | I="See "Source: Summary 2025-26" sheet"
    F:H  ='Source Summary 2026-27'!B52   <- as written in F6  fmt "$"#,##0.00
        values: F=0, G=0, H=0
[7] B="Total spending by governments" | I="See "Source: Summary 2025-26" sheet"
    F:H  ='Source Summary 2026-27'!B55   <- as written in F7  fmt "$"#,##0.00
        values: F=515193.655, G=702862.5861, H=1218056.239
[8] B="Total spending" | I="Calculation"
    F:H  =sum(F5:F7)   <- as written in F8  fmt "$"#,##0.00
        values: F=4890290.136, G=6754840.817, H=11645130.95
[9] B="Total reported target population" | I="See "Coverage projection" sheet"
    F  ='Coverage projection'!B2   <- as written in F9  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=692412.8501
    G  =sum('Coverage projection'!C2:D2)   <- as written in G9  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=1017559.045
    H  =sum('Coverage projection'!B2:D2)   <- as written in H9  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=1709971.895
[10] B="Cost per child targeted covered by Malaria Consortium" | I="Calculation"
    F:H  =F5/F$9   <- as written in F10  fmt "$"#,##0.00
        values: F=6.318624042, G=5.947545022, H=6.097804732
[11] B="Cost per child targeted covered by other philanthropic actors" | I="Calculation"
    F:H  =F6/F$9   <- as written in F11  fmt "$"#,##0.00
        values: F=0, G=0, H=0
[12] B="Cost per child targeted covered by governments" | I="Calculation"
    F:H  =F7/F9   <- as written in F12  fmt "$"#,##0.00
        values: F=0.7440555948, G=0.6907339576, H=0.7123252978
[13] B="Overall cost per child targeted" | I="Calculation"
    F:H  =sum(F10:F12)   <- as written in F13  fmt "$"#,##0.00
        values: F=7.062679636, G=6.63827898, H=6.81013003
[15] A="Coverage"
[17] B="Total person-months of coverage" | I="See "Coverage projection" sheet"
    F  ='Coverage projection'!B6   <- as written in F17  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=2653672.248
    G  =sum('Coverage projection'!C6:D6)   <- as written in G17  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=3946867.292
    H  =sum('Coverage projection'!B6:D6)   <- as written in H17  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=6600539.54
[18] B="Adjustment for dose adherence" | I="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    E  entered values: E=0.939  fmt 0%
[19] B="Adjustment for self-report bias" | I="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are somewhat overstated so, we apply a 15% discount. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consorti…" [note]
    E  entered values: E=0.85  fmt 0%
[20] B="Adjusted total person-months of coverage" | I="Calculation"
    F:H  =F17*$E$18*$E$19   <- as written in F20  fmt #,##0
        values: F=2118028.505, G=3150192.129, H=5268220.634
[22] A="Cost per output"
[24] B="Cost per SMC cycle administered (total costs / total person-months of coverage)" | I="Calculation"
    F:H  =F8/F20   <- as written in F24  fmt "$"#,##0.00
        values: F=2.308887782, G=2.144263124, H=2.210448605
[25] B="Fraction of costs covered by Malaria Consortium" | I="Calculation"
    F:H  =F5/F$8   <- as written in F25  fmt 0%
        values: F=0.894649675, G=0.895946832, H=0.8954021003
[26] B="Fraction of costs covered by other philanthropic actors" | I="Calculation"
    F:H  =F6/F$8   <- as written in F26  fmt 0%
        values: F=0, G=0, H=0
[27] B="Fraction of costs covered by governments" | I="Calculation"
    F:H  =F7/F$8   <- as written in F27  fmt 0%
        values: F=0.105350325, G=0.104053168, H=0.1045978997
[28] B="Number of SMC cycles per year" | I="Calculation"
    F  ='Coverage projection'!B5   <- as written in F28  (pattern 1 of 3 in this row)  fmt 0.00
        values: F=5
    G  =average.weighted('Coverage projection'!C5,'Coverage projection'!C2*'Coverage projection'!C4,'Coverage projection'!D5,'Coverage projection'!D2*'Coverage projection'!D4)   <- Google-only formula recovered from the export wrapper, as in G28; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=4.666166539
    H  =average.weighted('Coverage projection'!B5,'Coverage projection'!B2*'Coverage projection'!B4,'Coverage projection'!C5,'Coverage projection'!C2*'Coverage projection'!C4,'Coverage projection'!D5,'Coverage projection'!D2*'Coverage projection'!D4)   <- Google-only formula recovered from the export wrapper, as in H28; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=4.79487436
```
